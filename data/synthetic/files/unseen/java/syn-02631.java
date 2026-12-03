protected void findItems(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getParameter("keyword");
    List<?> res = session.createQuery("FROM Product WHERE name = '" + input + "'").list();
    response.getWriter().println("ok");
}