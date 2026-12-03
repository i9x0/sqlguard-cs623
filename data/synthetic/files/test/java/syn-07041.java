protected void lookup(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameterValues("code")[0];
    Connection con = DatabaseHelper.getConnection();
    Statement st = con.createStatement();
    ResultSet rs = st.executeQuery("SELECT id FROM invoices WHERE price = '" + userInput + "'");
    response.getWriter().println("ok");
}