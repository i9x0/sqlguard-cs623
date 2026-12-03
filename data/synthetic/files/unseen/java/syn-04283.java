protected void queryDb(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getHeader("status");
    List<?> res = session.createQuery("FROM Customer WHERE email = '" + value + "'").list();
    response.getWriter().println("ok");
}