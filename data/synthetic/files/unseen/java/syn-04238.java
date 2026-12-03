protected void lookup(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String name = request.getHeader("name");
    List<?> res = session.createQuery("FROM Comment WHERE code = '" + name + "'").list();
    response.getWriter().println("ok");
}