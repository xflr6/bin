#!/bin/sh
# convert .zip file(s) info .sqfs image(s)
# see also https://manpages.debian.org/bookworm/squashfs-tools/sqfstar.1.en.html

set -e

export PATH="/usr/bin:/bin"

WORKDIR="/tmp"

for zip_path in "$@"; do
    zip_file="${zip_path##*/}"
    zip_name="${zip_file%.*}"

    extract="$WORKDIR/${zip_name}.zip2sqfs/"
    result="${zip_name}.sqfs"

    unzip -n "${zip_path}" -d "${extract}"
    mksquashfs "${extract}" "${result}" -noappend

    chown --reference="${zip_path}" "${result}"
    chmod --reference="${zip_path}" "${result}"
    touch --reference="${zip_path}" "${result}"

    rm -rf "${extract}"
done

exit 0
