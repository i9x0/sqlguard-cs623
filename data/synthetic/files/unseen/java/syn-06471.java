protected void viewAccount(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // TODO: paging
    String input = request.getHeader("item");
    Connection con = DatabaseHelper.getConnection();
    Statement st = con.createStatement();
    st.addBatch("INSERT INTO customers (code) VALUES ('" + input + "')");
    st.executeBatch();
    response.getWriter().println("ok");
}