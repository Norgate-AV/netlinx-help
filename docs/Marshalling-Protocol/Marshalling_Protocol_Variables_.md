---
title: Marshalling_Protocol (Variables)
---

# Marshalling Protocol (Variables)

The protocol assumes that every Logical field (variable) is identified with a name or index,
type/size information and the actual data.

For example, if there is a 4 byte long integer field within a structure, the XML stream representing
that field would consist of 3 tags:

A name tag specifying the name of the variable, a type tag specifying a 4 byte unsigned value, and
the data. This concept is extended to all primitive, structure and array types.

The type of a field is always stored using W3C standard type declarations. The type of the field is
optional, as the data will be "stuffed" into whatever type matches the name of the parameter.

The specific formats of all the supported types are described in the table below:

<table data-cellspacing="0" width="666">
<colgroup>
<col style="width: 16%" />
<col style="width: 47%" />
<col style="width: 36%" />
</colgroup>
<tbody>
<tr class="hcp2">
<td colspan="3" class="hcp3" style="width: 100%" height="92"><p>Tag Types Supported in the XML Marshaller</p></td>
</tr>
<tr class="hcp2">
<td class="hcp3" style="width: 16.001%" height="92"><p>Type</p></td>
<td class="hcp3" style="width: 47.828%" height="92"><p>Description</p></td>
<td class="hcp3" style="width: 36.171%" height="92"><p>Stream Format</p></td>
</tr>
<tr class="hcp2">
<td class="hcp3" style="width: 16.001%" height="92"><p>BYTE</p></td>
<td class="hcp3" style="width: 47.828%" height="92"><p>Unsigned char/byte value.</p>
<p> If var is an element of an array, name is replaced with &lt;index&gt;&lt;/index&gt; and the index value, and the type is optional.</p>
<p>Typically, only &lt;var&gt;&lt;data&gt;Data&lt;/data&gt;&lt;/var&gt; is needed.</p></td>
<td class="hcp3" style="width: 36.171%" height="92"><p>&lt;var&gt;</p>
<p>&lt;name&gt;MyName&lt;/name&gt;</p>
<p>&lt;type&gt;ui1&lt;/type&gt;</p>
<p>&lt;data&gt;255&lt;/data&gt;</p>
<p>&lt;/var&gt;</p></td>
</tr>
<tr class="hcp2">
<td class="hcp3" style="width: 16.001%" height="46"><p>UWORD</p></td>
<td class="hcp3" style="width: 47.828%" height="46"><p>Unsigned short value. If var is an element of an array, name is replaced with &lt;index&gt;&lt;/index&gt; and the index value, and the type is optional.</p>
<p>Typically, only &lt;var&gt;&lt;data&gt;Data&lt;/data&gt;&lt;/var&gt; is needed.</p></td>
<td class="hcp3" style="width: 36.171%" height="46"><p>&lt;var&gt;</p>
<p>&lt;name&gt;MyName&lt;/name&gt;</p>
<p>&lt;type&gt;ui2&lt;/type&gt;</p>
<p>&lt;data&gt;65535&lt;/data&gt;</p>
<p>&lt;/var&gt;</p></td>
</tr>
<tr class="hcp2">
<td class="hcp3" style="width: 16.001%" height="46"><p>WORD</p></td>
<td class="hcp3" style="width: 47.828%" height="46"><p>Signed short value. If var is an element of an array, name is replaced with &lt;index&gt;&lt;/index&gt; and the index value, and the type is optional.</p>
<p>Typically, only &lt;var&gt;&lt;data&gt;Data&lt;/data&gt;&lt;/var&gt; is needed.</p></td>
<td class="hcp3" style="width: 36.171%" height="46"><p>&lt;var&gt;</p>
<p>&lt;name&gt;MyName&lt;/name&gt;</p>
<p>&lt;type&gt;i2&lt;/type&gt;</p>
<p>&lt;data&gt;-32767&lt;/data&gt;</p>
<p>&lt;/var&gt;</p></td>
</tr>
<tr class="hcp2">
<td class="hcp3" style="width: 16.001%" height="103"><p>ULONG</p></td>
<td class="hcp3" style="width: 47.828%" height="103"><p>4-byte unsigned value. If var is an element of an array, name is replaced with &lt;index&gt;&lt;/index&gt; and the index value, and the type is optional.</p>
<p>Typically, only &lt;var&gt;&lt;data&gt;Data&lt;/data&gt;&lt;/var&gt; is needed.</p></td>
<td class="hcp3" style="width: 36.171%" height="103"><p>&lt;var&gt;</p>
<p>&lt;name&gt;MyName&lt;/name&gt;</p>
<p>&lt;type&gt;ui4&lt;/type&gt;</p>
<p>&lt;data&gt;4294967295 &lt;/data&gt;</p>
<p>&lt;/var&gt;</p></td>
</tr>
<tr class="hcp2">
<td class="hcp3" style="width: 16.001%" height="77"><p>LONG</p></td>
<td class="hcp3" style="width: 47.828%" height="77"><p>4-byte signed value. If var is an element of an array, name is replaced with &lt;index&gt;&lt;/index&gt; and the index value, and the type is optional.</p>
<p>Typically, only &lt;var&gt;&lt;data&gt;Data&lt;/data&gt;&lt;/var&gt; is needed.</p></td>
<td class="hcp3" style="width: 36.171%" height="77"><p>&lt;var&gt;</p>
<p>&lt;name&gt;MyName&lt;/name&gt;</p>
<p>&lt;type&gt;ui4&lt;/type&gt;</p>
<p>&lt;data&gt;-2147483647 &lt;/data&gt;</p>
<p>&lt;/var&gt;</p></td>
</tr>
<tr class="hcp2">
<td class="hcp3" style="width: 16.001%" height="84"><p>FLOAT</p></td>
<td class="hcp3" style="width: 47.828%" height="84"><p>4-byte IEEE 754 float value. If var is an element of an array, name is replaced with &lt;index&gt;&lt;/index&gt; and the index value, and the type is optional.</p>
<p>Typically, only &lt;var&gt;&lt;data&gt;Data&lt;/data&gt;&lt;/var&gt; is needed.</p></td>
<td class="hcp3" style="width: 36.171%" height="84"><p>&lt;var&gt;</p>
<p>&lt;name&gt;MyName&lt;/name&gt;</p>
<p>&lt;type&gt;float.IEEE.754.32&lt;/type&gt;</p>
<p>&lt;data&gt;1.23&lt;/data&gt;</p>
<p>&lt;/var&gt;</p></td>
</tr>
<tr class="hcp2">
<td class="hcp3" style="width: 16.001%" height="97"><p>DOUBLE</p></td>
<td class="hcp3" style="width: 47.828%" height="97"><p>8-byte IEEE 754 float value. If var is an element of an array, name is replaced with &lt;index&gt;&lt;/index&gt; and the index value, and the type is optional.</p>
<p> Typically, only &lt;var&gt;&lt;data&gt;Data&lt;/data&gt;&lt;/var&gt; is needed.</p></td>
<td class="hcp3" style="width: 36.171%" height="97"><p>&lt;var&gt;</p>
<p>&lt;name&gt;MyName&lt;/name&gt;</p>
<p>&lt;type&gt;float.IEEE.754.64&lt;/type&gt;</p>
<p>&lt;data&gt;4.56&lt;/data&gt;</p>
<p>&lt;/var&gt;</p></td>
</tr>
<tr class="hcp2">
<td class="hcp3" style="width: 16.001%" height="62"><p>STRUCT</p></td>
<td class="hcp3" style="width: 47.828%" height="62"><p>A structure containing one or more fields. Each element within a structure is self-descriptive and can be any of the types in this table.</p>
<p> If the STRUCT is the outermost parent, then name is optional.</p>
<p> If STRUCT is an element of an array, name is replaced with &lt;index&gt;&lt;/index&gt; and the index value.</p></td>
<td class="hcp3" style="width: 36.171%" height="62"><p>&lt;STRUCT&gt;</p>
<p>&lt;name&gt;&lt;MyName&gt;&lt;/name&gt;</p>
<p>&lt;var&gt;…</p>
<p>&lt;/var&gt;</p>
<p>&lt;/STRUCT&gt;</p></td>
</tr>
<tr class="hcp2">
<td class="hcp3" style="width: 16.001%" height="124"><p>ARRAY</p></td>
<td class="hcp3" style="width: 47.828%" height="124"><p>Array of any one of the types in this table. Each element in an array is self-descriptive. The type of the parent is the type of the entire array.</p>
<p>Type is optional and generally not included when the array is an array of structures.</p>
<p>Current Length is optional.</p>
<p>Array can contain a series of items, a series of structures or a series of array.</p>
<p>Elements of an array should define an index instead of a name.</p>
<p>This is the commonly used format for structures but all types are allowed.</p></td>
<td class="hcp3" style="width: 36.171%" height="124"><p>&lt;array&gt;</p>
<p>&lt;name&gt;&lt;MyName&gt;&lt;/name&gt;</p>
<p>&lt;type&gt;Type&lt;/type&gt;</p>
<p>&lt;curLength&gt;100&lt;/curLength&gt;</p>
<p>&lt;var&gt;</p>
<p>&lt;index&gt;1&lt;/index&gt;…</p>
<p>&lt;/var&gt;</p>
<p>&lt;/array&gt;</p>
<p>...or ...</p>
<p>&lt;array&gt;</p>
<p>&lt;name&gt;&lt;MyName&gt;&lt;/name&gt;</p>
<p>&lt;type&gt;Type&lt;/type&gt;</p>
<p>&lt;curLength&gt;100&lt;/curLength&gt;</p>
<p>&lt;STRUCT&gt;</p>
<p>&lt;index&gt;1&lt;/index&gt;…</p>
<p>&lt;/STRUCT&gt;</p>
<p>&lt;/array&gt;</p>
<p>... or ...</p>
<p>&lt;array&gt;</p>
<p>&lt;name&gt;&lt;MyName&gt;&lt;/name&gt;</p>
<p>&lt;type&gt;Type&lt;/type&gt;</p>
<p>&lt;curLength&gt;100&lt;/curLength&gt;</p>
<p>&lt;array&gt;</p>
<p>&lt;index&gt;1&lt;/index&gt;…</p>
<p>&lt;/array&gt;</p>
<p>&lt;/array&gt;</p></td>
</tr>
<tr class="hcp2">
<td class="hcp3" style="width: 16.001%" height="93"><p>Array – String encoding (Strings)</p></td>
<td class="hcp3" style="width: 47.828%" height="93"><p>Array of unsigned characters. Data is encoded using String encoding.</p>
<p>Type and length are optional.</p></td>
<td class="hcp3" style="width: 36.171%" height="93"><p>&lt;array&gt;</p>
<p>&lt;name&gt;&lt;MyName&gt;&lt;/name&gt;</p>
<p>&lt;type&gt;Type&lt;/type&gt;</p>
<p>&lt;curLength&gt;100&lt;/curLength&gt;</p>
<p>&lt;string&gt;MyString&lt;/string&gt;</p>
<p>&lt;/array&gt;</p></td>
</tr>
<tr class="hcp2">
<td class="hcp3" style="width: 16.001%" height="124"><p>ARRAY – Binary Encoded</p></td>
<td class="hcp3" style="width: 47.828%" height="124"><p>Array of any one of the types in this table except structures. This is the default for all non-CHAR arrays but CHAR arrays can use this encoding as well. The type of the parent is the type of the entire array.</p>
<p>Type is optional and generally not included. Current Length is optional.</p>
<p>Style is LE for little Endian or BE for big Endian. BE is the default.</p>
<p>Size indicates the byte size but not the type. ByteSize=4 is used for LONG, SLONG, and FLOAT and means that 8 nibbles will be present for each element being encoded/decoded.</p></td>
<td class="hcp3" style="width: 36.171%" height="124"><p>&lt;array&gt;</p>
<p>&lt;name&gt;&lt;MyName&gt;&lt;/name&gt;</p>
<p>&lt;type&gt;Type&lt;/type&gt;</p>
<p>&lt;curLength&gt;100&lt;/curLength&gt;</p>
<p>&lt;encoded&gt;</p>
<p>&lt;style&gt;LE or BE&lt;/ style &gt;</p>
<p>&lt;size&gt;1,2,4,8&lt;/size&gt;</p>
<p>&lt;data&gt;01020304&lt;/data&gt;</p>
<p>&lt;/encoded&gt;</p>
<p>&lt;/array&gt;</p></td>
</tr>
</tbody>
</table>

## See Also

-   [Marshalling Protocol (Group of Bytes)](Marshalling_Protocol_Group_of_Bytes_.md)
-   [Marshalling Protocol: Encoding Notes](Marshalling_Protocol_Encoding_Notes.md)
-   [String Encoding](String_Encoding.md)
-   [Binary Array Encoding](Binary_Array_Encoding.md)
