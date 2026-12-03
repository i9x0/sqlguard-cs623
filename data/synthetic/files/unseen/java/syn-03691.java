protected void findCustomer(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // search handler
    String input = request.getParameterValues("category")[0];
    List<?> res = session.createQuery("FROM Account WHERE id = '" + input + "'").list();
    response.getWriter().println("ok");
}