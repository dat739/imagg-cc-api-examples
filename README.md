# imagg.cc API examples and ShareX config

Upload an image to [imagg.cc](https://imagg.cc/) with one HTTPS request and
get a direct link to the file. This repository has a ready ShareX uploader
config and short examples in curl, JavaScript and Python.

- API docs: https://imagg.cc/api/
- ShareX guide: https://imagg.cc/sharex/

## Get an API key

1. Open https://imagg.cc/account/ and sign in with Google or email. The
   account is free.
2. Create an API key. A free account can have up to three.

Keep the key on a server or on your own computer. The API does not accept
requests from other websites' pages in a browser.

## The request

`POST https://api.imagg.cc/v1/images` with a multipart form that has one
field, `image`, and the header `Authorization: Bearer <key>`.

```bash
curl --fail-with-body \
  -X POST https://api.imagg.cc/v1/images \
  -H "Authorization: Bearer $IMAGG_API_KEY" \
  -F "image=@./screenshot.png"
```

The answer is `201 Created`:

```json
{
  "success": true,
  "data": {
    "id": "tVp7mR4Xa",
    "url": "https://i.imagg.cc/tVp7mR4Xa.png",
    "mime_type": "image/png",
    "size_bytes": 184521,
    "width": 1024,
    "height": 1024,
    "created_at": "2026-08-30T12:00:00.000Z",
    "expires_at": "2026-09-29T12:00:00.000Z"
  }
}
```

`data.url` opens the image file itself, so it works in Markdown, HTML, forum
`[img]` tags and tools that need an image URL.

## Limits on the free plan

- JPEG, PNG, WebP or GIF, up to 7 MB per image.
- Links work for 30 days; `expires_at` gives the date.
- GPS coordinates and camera serial numbers are removed from photos.

Limits by plan and error codes are in the [API docs](https://imagg.cc/api/).

## ShareX

1. Download [`imagg.sxcu`](imagg.sxcu) and open it; ShareX offers to add the
   uploader.
2. In ShareX: Destinations → Custom uploader settings → imagg.cc → replace
   `YOUR_API_KEY` in the Authorization header with your key.
3. Set Destinations → Image uploader → Custom image uploader.

Every screenshot now uploads to imagg.cc and the direct link lands on your
clipboard.

## Examples

- [`examples/upload.sh`](examples/upload.sh) — curl
- [`examples/upload.mjs`](examples/upload.mjs) — Node.js 18 or newer, no packages
- [`examples/upload.py`](examples/upload.py) — Python 3 with `requests`

Each reads the key from the `IMAGG_API_KEY` environment variable and prints
the link.

## Licence

The examples and the config are released under the MIT licence. imagg.cc is
run by the author of this repository.
