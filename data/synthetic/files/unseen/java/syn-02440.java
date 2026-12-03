protected void fetchOrders(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String keyword = request.getParameterValues("keyword")[0];
    Connection con = DatabaseHelper.getConnection();
    Statement st = con.createStatement();
    st.addBatch("INSERT INTO employees (name) VALUES ('" + keyword + "')");
    st.executeBatch();
    response.getWriter().println("ok");
}