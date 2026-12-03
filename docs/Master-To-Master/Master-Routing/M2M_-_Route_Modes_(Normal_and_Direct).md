---
title: M2M - Route Modes (Normal and Direct)
---

# M2M - Route Modes (Normal and Direct)

There are two route modes in which masters can be configured to share their routing table.

-   The first and default is "normal", in this mode the master will share the entire routing table
    built from all interconnected masters.

-   The second is "direct"; in this mode the master will share a routing table that only contains
    itself. When using "direct" mode the master will only connect with the masters that are one hop
    away.

Consider the following system of interconnected NetLinx masters:

![](../../assets/img/M2M%20-%20System%201%20System%202.jpg)

In the figure above, arrows depict the direction of the initiated connection. I.e. System \#1
initiated the connection to System \#2 by having the IP address of System \#2 in its URL List.

As a diagnostic aid, the "show route" command can be issued from a Telnet session to show paths to
other masters. The following sample output is from a Telnet session connected to System \#5.

```text
>show route
Route Data:
System Route  Metric    PhyAddress
----------------------------------
1       2       2      TCP Socket=18 IP=192.168.12.76 Index=3
2       2       1      TCP Socket=18 IP=192.168.12.76 Index=3
3       2       2      TCP Socket=18 IP=192.168.12.76 Index=3
4       4       1      TCP Socket=16 IP=192.168.12.80 Index=1
-> 5    5       0      AxLink
106     106     1      TCP Socket=19 IP=192.168.12.106 Index=2
111     106     2      TCP Socket=19 IP=192.168.12.106 Index=2
```

<table class="hcp4" data-cellspacing="0" width="70.716%">
<colgroup>
<col style="width: 21%" />
<col style="width: 78%" />
</colgroup>
<tbody>
<tr class="hcp5">
<td class="hcp6"><p>Route Data:</p></td>
<td class="hcp8"><p>The “Route Data:” indicates which routing mode the master is using.</p>
<p>When the master is configured for route mode “normal”, nothing additional will be presented. When the master is configured for route mode “direct”, the following note will appear. “Direct Connect Only Mode”</p></td>
</tr>
<tr class="hcp5">
<td class="hcp9"><p>-&gt;:</p></td>
<td class="hcp10"><p>The "-&gt;" to the left of system number 5 indicates that system number 5 is the local system (i.e. the system that the Telnet session is connected to).</p></td>
</tr>
<tr class="hcp5">
<td class="hcp9"><p>System column:</p></td>
<td class="hcp10"><p>The System column lists all of the systems that are in the master’s routing table.</p></td>
</tr>
<tr class="hcp5">
<td class="hcp9"><p>Route column:</p></td>
<td class="hcp10"><p>The Route column indicates which system number packets are to be routed to in order to get to their destination. For example, to send a message from system #5 to system #1 the message must be sent to/through system #2.</p>
<p>You can see this visually in FIG. 9, or by examining the Route entry for System #1 in the "show route" table.</p></td>
</tr>
<tr class="hcp5">
<td class="hcp9"><p>Metric column:</p></td>
<td class="hcp10"><p>The Metric column indicates the number of system masters that the message must transverse/hop in order to get to its destination. For the example above, the metric is 2 because the message must enter system #2, then system #1.</p>
<p>Note that a metric of 16 or “Dead” indicates a route that is expected but does not exist. Further, since the maximum usable metric is 15 there is a limit of 16 masters in the width plus height of the master topology (see <a href="../../Design-Constraints-Topology/" id="A4" class="hcp11">M2M - Design Considerations, Constraints, and Topologies</a>).</p></td>
</tr>
<tr class="hcp5">
<td class="hcp9"><p>PhyAddress column:</p></td>
<td class="hcp10"><p>The PhyAddress column indicates the internal connection parameters used by the master to maintain the connection information.</p>
<ul>
<li><p>“TCP Socket=” - This is the IP socket that is used for this connection. Refer to “show TCP” for additional information.</p></li>
<li><p>“IP=” - This is the IP address of the masters used for this connection point.</p></li>
<li><p>“Index=” - This is the order in which the connection was established. When the master contains the entry in its URL List this often represents the order they were entered into the list.</p></li>
</ul></td>
</tr>
</tbody>
</table>

"Show route" supports the "/v" (verbose) parameter which will enable additional information about
the routing table.

This information is typically meaningful only to firmware engineering when diagnosing issues
involving route table transmissions. The additional information available is described as:

<table class="hcp4" data-cellspacing="0" width="71.041%">
<colgroup>
<col style="width: 23%" />
<col style="width: 76%" />
</colgroup>
<tbody>
<tr class="hcp5">
<td class="hcp6"><p>Current Time:</p></td>
<td class="hcp8"><p>The number of milliseconds since boot.</p></td>
</tr>
<tr class="hcp5">
<td class="hcp9"><p>Update Time:</p></td>
<td class="hcp10"><p>The milliseconds since boot when the next route table sync will occur.</p></td>
</tr>
<tr class="hcp5">
<td class="hcp9"><p>Normal Update Time:</p></td>
<td class="hcp10"><p>The milliseconds since boot when the next route table sync will occur.</p></td>
</tr>
<tr class="hcp5">
<td class="hcp9"><p>Triggered Update Time:</p></td>
<td class="hcp10"><p>The last time a triggered update occurred (ex. a new master came online, forcing a table update).</p>
<p>If no triggered update has occurred, the field will say <span class="hcp2">Max Time</span> (effectively -1)</p></td>
</tr>
<tr class="hcp5">
<td class="hcp9"><p>Timeout Time:</p></td>
<td class="hcp10"><p>The time that the next route table sync should have occurred by.</p></td>
</tr>
<tr class="hcp5">
<td class="hcp9"><p>Next Update:</p></td>
<td class="hcp10"><p><span class="hcp2">Normal</span> - indicates the next update will occur at the “Normal Update Time”.</p>
<p><span class="hcp2">Triggered</span>-  indicates the next update is occurring due to a triggered event.</p></td>
</tr>
<tr class="hcp5">
<td class="hcp9"><p>Flags column:</p></td>
<td class="hcp10"><p>The Flags column indicates if the route to that master has “changed” during the last route reporting cycle.</p>
<p> Upon the next reporting cycle with no new change, the field will be empty.</p></td>
</tr>
</tbody>
</table>

The end result of all this routing and connection data is that a device or master can communicate
with other devices or masters regardless of the physical connection of the device.

Note that masters may only be "connected" to each other via Ethernet/TCP/IP. As an example, NetLinx
Studio is running on a PC that is connected to System \#7 as device number 32002.

The routing capabilities of the NetLinx master allow NetLinx Studio to download IR codes to the
NXC-IRS4 (S=7 D=24), download a master firmware upgrade to NetLinx master \#1, and download new
touch panel pages to the touch panel on master \#1. All of this is possible simply by having NetLinx
Studio connected to a NetLinx master with M2M firmware.

## See Also

-   [M2M - Master Routing](M2M_-_Master_Routing.md)
-   [M2M - Design Considerations, Constraints, and Topologies](../Design-Constraints-Topology/index.md)
-   [Configuring and Programming M2M Systems](../Configuring-Programming/Configuring_and_Programming_M2M_Systems.md)
