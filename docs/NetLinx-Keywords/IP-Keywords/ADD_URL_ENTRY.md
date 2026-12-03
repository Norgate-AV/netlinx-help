---
title: ADD_URL_ENTRY
---

# ADD_URL_ENTRY

This function adds a URL entry to the specified device. The function requires a
pre-initialized URL_STRUCT  that will be sent to the specified device.

Syntax:

```netlinx
ADD_URL_ENTRY (DEV Device, URL_STRUCT URL)

```

Parameters:

- Device: Device number of the device that stores the URL; typically the local
  Master (0:1:0).

Note: If you are currently connected to another Master, you can use \<0:1:system
number of remote master\>.

- URL: URL_STRUCT that will be programmed into the device.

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

<table style="vertical-align: top;" width="66.773%" data-cellspacing="0">
<colgroup>
<col style="width: 15%" />
<col style="width: 15%" />
<col style="width: 9%" />
<col style="width: 56%" />
</colgroup>
<tbody>
<tr class="hcp8">
<td style="border: Solid 1px #c0c0c0; padding-right: 10px; padding-left: 10px"><p>Bit</p></td>
<td class="hcp10"><p>Mathematic Value</p></td>
<td class="hcp10"><p>Normal value</p></td>
<td class="hcp10"><p>Meaning</p></td>
</tr>
<tr class="hcp8">
<td class="hcp11"><p>Bit 0 1</p></td>
<td class="hcp13"><p>(0x01)</p></td>
<td class="hcp13"><p>1</p></td>
<td class="hcp13"><p>0 = Establish a UDP connection</p>
<p>1 = Establish a TCP connection</p></td>
</tr>
<tr class="hcp8">
<td class="hcp11"><p>Bit 1 2</p></td>
<td class="hcp13"><p>(0x02)</p></td>
<td class="hcp13"><p>0</p></td>
<td class="hcp13"><p>0 = Account information not included</p>
<p>1 = Include account information (User Name / Password) required to connect to remote URL</p></td>
</tr>
<tr class="hcp8">
<td class="hcp11"><p>Bit 2 4</p></td>
<td class="hcp13"><p>(0x04)</p></td>
<td class="hcp13"><p>0</p></td>
<td class="hcp13"><p>Unused</p></td>
</tr>
<tr class="hcp8">
<td class="hcp11"><p>Bit 3 8</p></td>
<td class="hcp13"><p>(0x08)</p></td>
<td class="hcp13"><p>0</p></td>
<td class="hcp13"><p>Unused</p></td>
</tr>
<tr class="hcp8">
<td class="hcp11"><p>Bit 4 16</p></td>
<td class="hcp13"><p>(0x10)</p></td>
<td class="hcp13"><p>0</p></td>
<td class="hcp13"><p>Establish a <span style="font-style: italic;">Temp Connection</span>. A Temp Connection is one that is set, but is not stored in flash, and therefore is not restored when the master reboots.  If the NetLinx code is adding URL entries, it is recommended to make them temporary so that the flash is not constantly being written, especially since the code handles all the connections anyway.</p></td>
</tr>
<tr class="hcp8">
<td class="hcp11"><p>Bit 5 32</p></td>
<td class="hcp13"><p>(0x20)</p></td>
<td class="hcp13"><p>0</p></td>
<td class="hcp13"><p>Source of URL:</p>
<p>0 = Programmed by the IDE.</p>
<p>1 = Programmed by NetLinx <a href="./" id="A21" class="hcp15">ADD_URL_ENTRY</a>.</p></td>
</tr>
<tr class="hcp8">
<td class="hcp11"><p>Bit 6 64</p></td>
<td class="hcp13"><p>(0x40)</p></td>
<td class="hcp13"><p>0</p></td>
<td class="hcp13"><p>Encoded status indication (Read only)</p>
<p>These 2 bits together form one of 4 possible codes indicating the status of the connection</p></td>
</tr>
<tr class="hcp8">
<td class="hcp11"><p>Bit 7 128</p></td>
<td class="hcp13"><p>(0x80)</p></td>
<td class="hcp13"><p>0x00</p></td>
<td class="hcp13"><p>Looking up IP address or URL:</p>
<p>0x40 – Connecting to URL</p>
<p>0x80 – Waiting for connection to establish</p>
<p>0xC0 – Connected.</p></td>
</tr>
</tbody>
</table>

 

Result:

- 0: Success

- -1: Specified device is invalid or is not online

- -2: Time out occurred

- -3: Function is already actively adding a URL entry (i.e. busy)

- -4: Add failed

Note: NetLinx automatically sets bit 5 of the Flags member of the URL_STRUCT
structure.

See Also

- [IP Keywords](IP_Keywords.md)

- [IP Communication](../../IP-Communication/index.md)
