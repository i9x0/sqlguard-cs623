protected void getInvoice(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getParameterValues("code")[0];
    Connection con = DatabaseHelper.getConnection();
    String stmtText = "SELECT id FROM posts WHERE email = '" + input + "'";
    Statement st = con.createStatement();
    ResultSet rs = st.executeQuery(stmtText);
    response.getWriter().println("ok");
}