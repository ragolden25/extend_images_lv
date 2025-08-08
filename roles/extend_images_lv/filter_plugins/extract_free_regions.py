def extract_free_regions(zipped):
    parted_output, disk = zipped
    lines = parted_output.get("stdout", "").splitlines()
    regions = []
    for line in lines:
        if 'free' not in line:
            continue
        parts = line.split(':')
        if len(parts) >= 4 and parts[4].strip().startswith('free'):
            try:
                start = float(parts[1].rstrip('GiB'))
                end = float(parts[2].rstrip('GiB'))
                size = float(parts[3].rstrip('GiB'))
                if size > 1.0:
                    regions.append({
                        'disk': disk,
                        'start': round(start, 2),
                        'end': round(end, 2),
                        'size': round(size, 2)
                    })
            except Exception:
                continue
    return regions

class FilterModule(object):
    def filters(self):
        return {
            'extract_free_regions': extract_free_regions
        }
