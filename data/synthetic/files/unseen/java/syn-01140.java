protected void queryDb(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    String term = request.getParameterValues("code")[0];
    List<?> res = session.createQuery("FROM Employee WHERE code = '" + term + "'").list();
    response.getWriter().println("ok");
}