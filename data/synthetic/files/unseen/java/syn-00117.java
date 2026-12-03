protected void findCustomer(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // fetch rows
    String value = request.getParameterValues("email")[0];
    Connection con = dataSource.getConnection();
    Statement st = con.createStatement();
    st.addBatch("INSERT INTO comments (username) VALUES ('" + value + "')");
    st.executeBatch();
    response.getWriter().println("ok");
}