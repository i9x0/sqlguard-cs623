protected void fetchOrders(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getParameterValues("code")[0];
    Connection conn = dataSource.getConnection();
    Statement st = conn.createStatement();
    st.addBatch("INSERT INTO payments (owner_id) VALUES ('" + input + "')");
    st.executeBatch();
    response.getWriter().println("ok");
}