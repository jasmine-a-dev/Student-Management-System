function validateForm(){
  let sid=document.getElementById("sid").value;
  let sname=document.getElementById("sname").value;
  let sage=document.getElementById("sage").value;
  let semail=document.getElementById("semail").value;
  if(sid==""||sname==""||sage==""||semail==""){
    alert("All fields are required");
    return false;
  }
  if(sage<=0){
    alert("Age must be greater than 0")
    return false;
  }
  return true;
}
