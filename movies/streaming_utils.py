# movies/streaming_utils.py
from django.http import StreamingHttpResponse, HttpResponse
import os

def stream_video(request, path):
    """
    Streams large video files efficiently using HTTP range requests.
    """
    file_path = path
    file_size = os.path.getsize(file_path)
    range_header = request.headers.get('Range', '').strip()
    start, end = 0, file_size - 1

    if 'bytes=' in range_header:
        bytes_range = range_header.replace('bytes=', '').split('-')
        if bytes_range[0]:
            start = int(bytes_range[0])
        if len(bytes_range) > 1 and bytes_range[1]:
            end = int(bytes_range[1])

    chunk_size = 8192  # 8 KB per chunk
    length = end - start + 1

    def file_iterator(path, start, length, chunk_size):
        with open(path, 'rb') as f:
            f.seek(start)
            remaining = length
            while remaining > 0:
                data = f.read(min(chunk_size, remaining))
                if not data:
                    break
                remaining -= len(data)
                yield data

    response = StreamingHttpResponse(
        file_iterator(file_path, start, length, chunk_size),
        status=206
    )
    response['Content-Type'] = 'video/mp4'
    response['Content-Range'] = f'bytes {start}-{end}/{file_size}'
    response['Accept-Ranges'] = 'bytes'
    return response
