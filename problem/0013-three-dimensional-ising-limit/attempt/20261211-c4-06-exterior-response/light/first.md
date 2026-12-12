# 有号位置的一次矩与转动

本端 ising-c4-06。采用[等距稿](isometry.md)、[联合谱 (1)](../scalar/spin.md)、[07 自旋图 (3)–(4)](../../20261211-ising-c4-07-radial-comparison/wave/regular.md)与[调和波转动 (5)](../../20261211-ising-c4-07-radial-comparison/wave/transfer.md)的候选输入。这里取伸缩不变概率。$j$ 的方向按换轴因子 $((v-iM)/(v+iM))^j$，写
$$
          J_*=jM,\qquad T_v=2J_* /(v^2+M^2).
$$
07 的物理转动 $J$ 与 $J_*$ 差至多一个整体符号。以下由已有公式在同一组测试上的相容性确定所需符号。

## 结论

对 $g\in C_c^\infty(\mathbb R^\times)$，有
$$
 \boxed{\quad
  -\int x\,\langle B_g(x),\mu(dx)B_g(x)\rangle
        =c\int x\,|g'(x)-2g(x)/x|^2\,\frac{dx}{|x|^4} ,
        \qquad c=3D/4 .
       \quad}                                                       \tag{1}
$$
$B_g$ 的约定是 [能量稿](energy.md) 中的 $g''(-x)$，故左侧有负号。$c$ 用 [02 双动量 (1)](../../20261211-ising-c4-02-entropy/pairing.md)。左侧有绝对收敛。将 $g(x)=x^2 h(x)$ 代入，右边只剩 $c\int x|h'(x)|^2 dx$。这条约束含有符号，尚不能任意将 $x$ 换成 $|x|$。

## 改进参数差商

令 $\|u\|_E=\|(1+M^2)^{1/2}u\|$。用 $w(p)=\nu(p) Z_1$，$u(p)=\nu(1)Z_p$。由[等距稿 (1)](isometry.md)的模糊收敛及对环带的上盖，
$$
       \langle Z_1,\mu\{R\le |x|\le 2R\}Z_1\rangle
                               \le C R^{-3}\qquad(R\ge1).           \tag{2}
$$
对 $R\le1$ 可用 $\|\Lambda Z_1\|^2/R^2$。$0<|p|<1/2$ 时，
$$
          \|w'(p)-2w(p)/p\|_E\le C |p|^{3/2}.                      \tag{3}
$$
事实上其剖面是 $a(x)=-ix e^{ipx}-(2/p)(1-e^{ipx})$。$a(0)=0$，$a'(x)=(i+px)e^{ipx}$，故
$$
        |a'(x)-a'(0)|\le C\min(|px|^2,|px|).
$$
按 07 自旋图稿 (4) 的差商论证及[调和能量 (2)](energy.md)分开实虚，范数平方至多常数乘 $\int |a'(x)-a'(0)|^2\langle Z_1,\mu(dx)Z_1\rangle$。在 $|x|=1,|p|^{-1}$ 分段求二幂和，按 (2) 得 $O(|p|^3)$。对无界剖面也可在 $a-a'(0)x$ 上先取紧截断，导数保持同型上盖。原剖面的读数不受仿射一次项影响。

设 $P$ 投到 $|j|\ge3$。由[完整向量](../../20261211-ising-c4-07-radial-comparison/global/vector.md)，
$$
        p^{-2} P w(p)=\mathscr R(1+p)P u(p).
$$
在质量、自旋紧带上取导数，乘回 $p^2$。移到左侧的两项合并成 (3)。另有 $\|u'(p)\|_E\le C|p|^{-1/2}$，见 07 自旋图稿 (4)。由换轴相位的导数及 $1+p\asymp1$，解除谱带得
$$
      \|J_* (1+M^2)^{-1/2} w(p)\|
                               \le C |p|^{3/2}.                      \tag{4}
$$
低自旋部分用 $\|w(p)\|\le Cp^2$。故 $\||J_*|^{1/2} w(p)\|\le C|p|^{7/4}$。更重要的是 (4) 保留了全一次的自旋。

## 从联合谱取矩

写 $u_v(g)=v^2G(g)Z_v$，$D_v=(1+M^2/v^2)^{1/2}$，$v\ge1$。则
$$
                  \sup_{v\ge1}\|T_v D_v u_v(g)\|\le C_g .          \tag{5}
$$
由 $g(0)=0$，按 Fourier 表达只须对 $v^2\nu(p)Z_v$ 积分。在 $|p|\le v/2$，伸缩将 (5) 中该项范数换成 $2v^{3/2}\|J_*(1+M^2)^{-1/2}w(p/v)\|$，故由 (4) 得 $C|p|^{3/2}$。在 $|p|>v/2$，07 自旋图稿 (4) 后一次自旋的多项式上盖可用。具体是紧带微分后 $\|J_*((1+s)^2+M^2)^{-1/2}P w(s)\|$ 有多项式上盖。换回 $1+M^2$ 只多付 $1+|1+s|$。这给全轴可积上盖，按闭图得 (5)。

于是[联合谱 (1)](../scalar/spin.md)第二式中取 $F=-T$ 的一次矩可由有界截断和 (5) 实现。对实 $g$，
$$
  -\int x\langle B_g,\mu(dx)B_g\rangle
    =\lim_{v\to\infty}\langle D_vu_v(g),T_v D_vu_v(g)\rangle
    =\lim_{v\to\infty}2v^2\langle G(g) Z_v,J_* G(g)Z_v\rangle .      \tag{6}
$$
一次矩有绝对收敛，二次矩有限。按[07 调和波转动 (5)](../../20261211-ising-c4-07-radial-comparison/wave/transfer.md)，最后一项等于
$$
  \delta\lim_{v\to\infty}\left[
     v^2\langle Z_v,G(xg'^2-(g^2)')Z_v\rangle
        +2v^2\langle G(g')Z_v,G(g)Z_v\rangle\right],
       \qquad J_*=\delta J,\quad\delta\in\{1,-1\}.
$$
第二项由[能量稿 (1)](energy.md)为 $O_g(v^{-2})$，第一项按[等距稿 (4)](isometry.md)取极限，得到
$$
                \delta c\int(xg'^2-2gg')\,\frac{dx}{|x|^4}.
$$
对 $gg'$ 作一次分部积分给 (1) 右侧乘 $\delta$。

## 固定符号

取非零实 $g$ 支在正半轴，令 $g_n(t)=g(t)\cos(nt)$。上述最后一式中不含 $\delta$ 的因子增长为正的 $n^2$ 量级。对 $x>0$，$B_{g_n}(x)$ 只有平滑核项，其 $\mu$ 范数的正侧一次矩一致有界。故 (6) 左侧不可能趋向负无穷，必有 $\delta=1$。

核对平滑项。按质量变量作 Fourier 反演，$q^2 v_q$ 的两列中，除了位置在零的多项式项，分别为 $M^4/(q^2+M^2)$ 和 $M^3 q/(q^2+M^2)$。在 $x>0,t\in\operatorname{supp}g$，用的相位为 $e^{-iq(x+t)}$，多项式消失，剩余向量为
$$
          B_{g_n}(x)=\frac12\int g_n(t)
                        (J_t-iJ_w)\,[M^3 e^{-M(x+t)}]\,dt .
$$
此处 $J_t$ 的下标是标签。可先在紧质量带用常规 Fourier 反演，或先对 $q$ 的积分加阻尼。对 $x\in[R,2R]$，该式的膨胀平方范数至多 $C_g(1+R)^{-7}$。例如把 $e^{-Mx}$ 在 $x=3R/2$ 展开，$j$ 项的普通质量范数在乘上 $(R/2)^j/j!$ 后由 $C_g(1+R)^{-7/2}(1+j)^3 3^{-j}$ 上盖，来自 $M^{3+j}$ 指数积分。每个标量系数再乘 $\mu$ 时用总量一控制。按二幂环带乘 $2R$ 求和即给所用一致上盖。前面的反演亦可在初始积分中按质量带逼近，因 $\int|\varphi_n(q)| q^2\|v_q\|dq$ 对每个固定 $n$ 有限。

至此实测试的 (1) 成立。实结构及实极化给复测试。上述符号确认是从所列物理和换轴输入的一致性提取，若采用相反方向的自旋定义，$T_v$、相位及物理型须一并改写。
