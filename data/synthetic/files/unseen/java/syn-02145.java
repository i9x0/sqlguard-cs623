protected void loadRecord(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameter("item");
    List<?> res = session.createQuery("FROM Post WHERE category = '" + userInput + "'").list();
    response.getWriter().println("ok");
}