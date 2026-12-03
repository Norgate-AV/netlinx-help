---
title: WC_DATA_FEED
---

# WC_DATA_FEED

_Note: Please see the “Listview Buttons & Dynamic Data” section of the **TPD5
Instruction Manual** for a detailed description of format and usage of the
WC_DATA_FEED structure._

The WC_DATA_FEED structure contains information describing a
[WIDECHAR](../WIDECHAR.md) Listview Dynamic Data feed.

WC_DATA_FEED structure fields:

- NAME – A string identifying the data feed name

- DESCRIPTION – A WIDECHAR string containing a short description of the data
  feed

- SOURCE – A WIDECHAR string describing the source of the data feed

- LASTUPDATE – A LONG value to indicate the time of the last update

See Also

- \_[WC_DATA_CREATE_FEED](WC_DATA_CREATE_FEED.md)

- [DATA_FEED](../DATA_FEED.md)

- [DATA_CREATE_FEED](../DATA_CREATE_FEED.md)

- [DATA_DELETE_FEED](../DATA_DELETE_FEED.md)

- [DATA_PUBLISH_FEED](../DATA_PUBLISH_FEED.md)

- [DATA_GET_PUBLISHED_FEED](../DATA_GET_PUBLISHED_FEED.md)
