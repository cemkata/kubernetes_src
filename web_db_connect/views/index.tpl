<!DOCTYPE html>
<html>
<head>
 <title>List of:</title>
 <link rel='stylesheet' href='/static/style_main.css'>
<style>
</style>
</head>
<html>
   <body>
<div>
 <table>
    <tr><td colspan="3"><input type="button" class="btnDarkRed" onclick="location.href='./add';" value="Add"></td></tr>
	% for i in items:
	   <tr>
		 <td><p>{{i[1]}}</p></td>
		 <td><input type="button" title="Edit" class="btnRed smallBtn" onclick="location.href='./edit?textID={{i[0]}}';" value="&#9998;" /></td>
		 <td><input type="button" title="Delete" class="btnRed smallBtn" onclick="confirmDelete('./delete?textID={{i[0]}}');" value="&#128465;" /></td>
	   </tr>
	% end
	

	<script>
	function confirmDelete(url) {
		if (confirm('Are you sure you want to delete this?')) {
		  const xhr = new XMLHttpRequest();
		  xhr.open("DELETE", url);
		  xhr.send();
		  xhr.onload = () => {
			if (xhr.readyState == 4 && xhr.status == 200) {
				location.reload();
			} else {
				alert(`Error: ${xhr.status}`);
			}
		  };
		  //window.location.href = url
		}
	}
	</script>
	</table>
</div>
   </body>
</html>