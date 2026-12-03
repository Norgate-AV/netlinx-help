---
title: GET_URL_LIST
---

# GET_URL_LIST

Returns a list of URLs that the specified device is programmed to actively
attempt to connect to.  The function requires an array of URL_STRUCT structures
that will get filled in with the device’s URL list.

```netlinx linenums="1"
SLONG GET_URL_LIST(DEV Device,URL_STRUCT UrlList[ ],INTEGER Type)
```

Note: The [LONG](../LONG.md) command cannot pass negative numbers, so if you have
errors these will never be recognized. [SLONG](../SLONG.md) must be assigned or
errors will be typecast to positive numbers.

Parameters:

- Device - device from which the URLs will be retrieved.

- UrlList - array of URL_STRUCTs that will receive the device’s URLs.

- Type - indicates the type(s) of URLs desired-NetLinx language programmed, IDE
  programmed, or both.

- 0 = All URLs

- 1 = NetLinx programmed URLs

- 2 = IDE programmed URLs

Result:

The function returns the number of URLs updated in the supplied array of
URL_STRUCTs.

- -1 = specified device is invalid or is not online

- -2 = request timed out

Remarks:

URLs may be programmed via either NetLinx Studio or via the NetLinx
[ADD_URL_ENTRY](ADD_URL_ENTRY.md) function.

The Type parameter filters the list of URLs such that only the desired URLs are
returned in the URL_STRUCT(s).

This function requires an array of URL_STRUCTs.

The URL_STRUCT is predefined as follows:

```netlinx linenums="1"
STRUCTURE URL_STRUCT

{

  CHAR     Flags;           // Connection Type (normally 1)

  INTEGER  Port;            // TCP port (normally 1319)

  CHAR     URL[128];        // string: URL or IP address

  CHAR     User[20];        // optional account info for ICSPS

  CHAR     Password[20];    // optional account info for ICSPS

}
```

The following definitions exist for the Flags member of the URL_STRUCT
structure.

```netlinx linenums="1"
CONSTANT CHAR URL_Flg_TCP = 1 // TCP connection

CONSTANT CHAR URL_Flg_Stat_PrgNetLinx = $20 // URL set by

                                            // NetLinx ADD_URL_ENTRY

CONSTANT CHAR URL_Flg_Stat_Mask = $C0       // status mask

CONSTANT CHAR URL_Flg_Stat_Lookup = $00     // Looking up IP

CONSTANT CHAR URL_Flg_Stat_Connecting = $40 // connecting

CONSTANT CHAR URL_Flg_Stat_Waiting  = $80   // waiting

CONSTANT CHAR URL_Flg_Stat_Connected = $C0  // connected
```

The Flags member is a bit field that is used for several different purposes.
 Each bit is defined in the table below:

<table style="vertical-align: top;" width="66.283%" data-cellspacing="0">
<colgroup>
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 9%" />
<col style="width: 58%" />
</colgroup>
<tbody>
<tr class="hcp7">
<td style="border: Solid 1px #c0c0c0; padding-right: 10px; padding-left: 10px"><p>Bit</p></td>
<td class="hcp9"><p>Mathematic Value</p></td>
<td class="hcp9"><p>Normal value</p></td>
<td class="hcp9"><p>Meaning</p></td>
</tr>
<tr class="hcp7">
<td class="hcp10"><p>Bit 0 1</p></td>
<td class="hcp12"><p>(0x01)</p></td>
<td class="hcp12"><p>1</p></td>
<td class="hcp12"><p>0 = Establish a UDP connection</p>
<p>1 = Establish a TCP connection</p></td>
</tr>
<tr class="hcp7">
<td class="hcp10"><p>Bit 1 2</p></td>
<td class="hcp12"><p>(0x02)</p></td>
<td class="hcp12"><p>0</p></td>
<td class="hcp12"><p>0 = Account information not included</p>
<p>1 = Include account information (User Name / Password) required to connect to remote URL</p></td>
</tr>
<tr class="hcp7">
<td class="hcp10"><p>Bit 2 4</p></td>
<td class="hcp12"><p>(0x04)</p></td>
<td class="hcp12"><p>0</p></td>
<td class="hcp12"><p>Unused</p></td>
</tr>
<tr class="hcp7">
<td class="hcp10"><p>Bit 3 8</p></td>
<td class="hcp12"><p>(0x08)</p></td>
<td class="hcp12"><p>0</p></td>
<td class="hcp12"><p>Unused</p></td>
</tr>
<tr class="hcp7">
<td class="hcp10"><p>Bit 4 16</p></td>
<td class="hcp12"><p>(0x10)</p></td>
<td class="hcp12"><p>0</p></td>
<td class="hcp12"><p>Establish a <span class="hcp1">Temp Connection</span>. A Temp Connection is one that is set, but is not stored in flash, and therefore is not restored when the master reboots.  If the NetLinx code is adding URL entries, it is recommended to make them temporary so that the flash is not constantly being written, especially since the code handles all the connections anyway.</p></td>
</tr>
<tr class="hcp7">
<td class="hcp10"><p>Bit 5 32</p></td>
<td class="hcp12"><p>(0x20)</p></td>
<td class="hcp12"><p>0</p></td>
<td class="hcp12"><p>Source of URL:</p>
<p>0 = Programmed by the IDE.</p>
<p>1 = Programmed by NetLinx <a href="../ADD_URL_ENTRY/" id="A2" class="hcp6">ADD_URL_ENTRY</a>.</p></td>
</tr>
<tr class="hcp7">
<td class="hcp10"><p>Bit 6 64</p></td>
<td class="hcp12"><p>(0x40)</p></td>
<td class="hcp12"><p>0</p></td>
<td class="hcp12"><p>Encoded status indication (Read only)</p>
<p>These 2 bits together form one of 4 possible codes indicating the status of the connection</p></td>
</tr>
<tr class="hcp7">
<td class="hcp10"><p>Bit 7 128</p></td>
<td class="hcp12"><p>(0x80)</p></td>
<td class="hcp12"><p>0x00</p></td>
<td class="hcp12"><p>Looking up IP address or URL:</p>
<p>0x40 – Connecting to URL</p>
<p>0x80 – Waiting for connection to establish</p>
<p>0xC0 – Connected.</p></td>
</tr>
</tbody>
</table>

Example:

```netlinx
URL_STRUCT UrlList [10]

```

Result =

```netlinx linenums="1"
GET_URL_LIST(0:0:0,UrlList,0) (* Get ALL URLs *)
```

-or-

```netlinx linenums="1"
GET_URL_LIST(0:0:0,UrlList,1) (* Get NetLinx- programmed URLs *)
```

-or-

```netlinx linenums="1"
GET_URL_LIST(0:0:0,UrlList,2) (* Get IDE-programmed URLs *)
```

See Also

- [IP Keywords](IP_Keywords.md)

- [IP Communication](../../IP-Communication/index.md)
