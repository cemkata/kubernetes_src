<!DOCTYPE html>
<html>
<head>
<title>Set new name</title>
<link rel='stylesheet' href='/static/style.css'>
<meta http-equiv="Content-Type" content="text/html; charset=utf-8">
<style>
/*<!--https://www.w3schools.com/css/css_form.asp -->*/
</style>

</head>
<body>
<h3>Name:</h3>
<div>

% if defined('name'):
	<form action="./update" method="POST">
% else:
	<form action="./save" method="POST">
% end


	<label for="name">Text:</label><label style="color:red">*</label>
% if defined('name'):
	<input type="text" id="name" name="name" value="{{name}}" required>
	<input type="hidden" id="txt_id" name="txt_id" value="{{txt_id}}" required>
% else:
	<input type="text" id="name" name="name" required>
% end
	<br><br>
	<input type="submit" value="Submit">
</form>
</div>
<input type="button" id = "backButton" onclick="window.history.back();" value="Back" />
</body>
</html>