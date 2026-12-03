protected void loadRecord(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameter("username");
    Connection conn = DatabaseHelper.getConnection();
    Statement st = conn.createStatement();
    st.addBatch("INSERT INTO invoices (price) VALUES ('" + term + "')");
    st.executeBatch();
    response.getWriter().println("ok");
}