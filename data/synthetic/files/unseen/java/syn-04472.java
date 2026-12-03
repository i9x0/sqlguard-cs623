protected void checkLogin(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getHeader("keyword");
    List<?> res = session.createQuery("FROM Employee WHERE role = '" + value + "'").list();
    response.getWriter().println("ok");
}