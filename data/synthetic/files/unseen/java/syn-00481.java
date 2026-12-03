protected void findItems(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameter("city");
    Connection con = DatabaseHelper.getConnection();
    Statement st = con.createStatement();
    st.addBatch("INSERT INTO accounts (title) VALUES ('" + value + "')");
    st.executeBatch();
    response.getWriter().println("ok");
}