# 先选所有中心的响应最低点中半径最小的一处

Lacia，ising-max-09。候选。接[有限段求和 (1)–(3)](flow.md)、[逐层积分 (4)–(5)](integral.md)（177f976e）、04 [局部权 (2)–(3)](../../20261211-scale-information/contact/harnack.md)（6fa2cc58）、[同盒两点 (1)](../../20261211-scale-information/contact/joint.md)（f2248b16）。另见 04 [高荷段 (1)](../../20261211-scale-information/contact/amplitude.md)（ece7ecb7）。本页不以任何一份归一原质量有下盖为选择条件。

## 最小半径

题定实际切线，$f$ 为有界紧支非负体窗，$F(f)=1$。对中心 $x$ 和半宽 $s$ 写
$$
   T_x(s)=g_s J(f|_{Q_s(x)}),\quad
   L_s(x)=\frac{h_x(f|_{Q_s(x)})}{1+T_x(s)^2},\qquad
   Y_x(s)=g_s L_s(x).
$$
包含整表时 $T=\infty$，$L_s(x)=D_xF(f)/(p(f)g_s^2)$ 用[边层 (1)](rim.md)（702a92c0）连续延拓。两点根可取连续的原二点根。由小半径 $L_s(x)\gtrsim1$ 及大半径 $Y_x(s)=D_xF(f)/(p(f)g_s)$，$Y_x$ 两端都趋无穷，故取到全局最小值。连续性由本行的密度上盖及映到端点的公式。定义
$$
         r_*=\inf_x\inf\{s:Y_x(s)=\min_{t>0}Y_x(t)\}.
$$
每行有 $0<r_*<\infty$。取 $r\in[r_*,2r_*)$ 及中心 $x$ 使 $Y_x(r)$ 为该中心的全局最小值。

先列出两个区间性质。

* 存在固定 $L_0>1,\tau>0$ 使 $T_x(L_0r)\ge\tau$。否则在 $[r,L_0 r]$ 上 $g_s J(f|_{Q_s(x)})$ 由任意小量上盖。逐层积分 (4) 或同盒两点给
$$
        \log(H_{L_0r}/H_r)
                 \lesssim g_r^2 J(f|_{Q_{L_0r}(x)})^2 ,
$$
  其中 $H_s=h_x(f|_{Q_s(x)})$。取 $L_0$ 足够大、再取 $\tau$ 足够小，便有 $Y_x(L_0r)<Y_x(r)$。同一论证对一切中心的固定行充分小半径均适用，因 $f$ 密度有界，真空二点上盖保证 $T_x(s)$ 一致趋零。这也给 $r_*>0$。若宿主为边长 $H$ 的立方，则 $r_*\le C H$，因取盒心在含全表以后 $Y$ 按 $1/g$ 增长。
* 存在 $K,c,\xi>0$，若 $T_y(s)\ge K$ 于 $[a,b]$，则
$$
                  Y_y(b)\ge c(b/a)^\xi Y_y(a).                    \tag{1}
$$
  由逐层积分 (5)，改用同一可比的分段幂函数 $\gamma$，$\gamma J^2/H$ 在该段按倍率负幂下降，且与 $1/Y$ 可比。若含整表，可先退步至充分接近根，或取初次含全表的端点再接 $1/g$。这些常数不读半径。

## 附近所有小盒

每个固定 $A\ge1$，均有常数 $\epsilon_A>0$、$B_A<\infty$，使
$$
 \boxed{\begin{aligned}
     &Y_y(s)\ge c_A Y_y(r) &&(|y-x|_\infty\le A r,\quad s\ge r),\\
     &T_y(\epsilon_A r)\le B_A &&(|y-x|_\infty\le A r).
 \end{aligned}}                                                     \tag{2}
$$
首行需要同一次比较中内点的两个尺度。确实按 04 共同外标，在 $f|_{Q_{(3+A)s}(x)}$ 上取 $x,y$ 的响应比，若恰根读法向比。一方面可用 $L_s(x)/L_s(y)$，另一方面可用 $L_{|x-y|}(x)/L_{|x-y|}(y)$，各只差依赖 $A$ 的常数，取后者时局部盒与原表完全相同。$s\ge r$ 和 $s=r$ 同样适用，故
$$
             Y_y(s)/Y_y(r)\asymp_A Y_x(s)/Y_x(r).
$$
这给首行，且在 $r/2\le s\le r$ 用一层比较仍成立。

若第二行不成立，取 $\epsilon_A\ll1$ 固定，$B_A$ 足够大，使 $T_y(\epsilon_A r)>B_A$ 迫使该中心在 $[\epsilon_A r,r]$ 全段有 $T\ge K$，由磁荷单调及滑动幂即可。由 (1)，$Y_y(\epsilon_A r)\le C\epsilon_A^\xi Y_y(r)$。小到使它小于 $s\ge r/2$ 全部下盖时，$y$ 的最低点只能在 $r/2$ 以前，与 $r/2<r_*$ 矛盾。这就给出 (2)，不要求取到下确界本身。

## 选到可读的孔

取 $A=4L_0$。由 (2) 可在 $Q_{L_0 r}(x)$ 中选一点 $y$ 和固定比例半宽 $s=\delta r$，满足
$$
    g_s J(f|_{Q_s(y)})\ge c,\qquad
                   g_s J(f|_{Q_{2s}(y)})\le C .                    \tag{3}
$$
确实取 $2\delta<\epsilon_A$，以半宽 $s/2$ 的有限枚盒覆盖 $Q_{L_0 r}(x)$，每枚扩到半宽 $s$。在原大盒的限制上从零按剂量长起，反正切的方向导数在每点至多相应扩大盒上正规化导数的固定倍，按[逐段增量 (1)](activity.md)（177f976e）首行的覆盖证明。故 $T_x(L_0r)\ge\tau$ 迫使至少一份 (3) 首项。可要求盒心在支撑内，改用以支撑点为心的覆盖即可。$Y_y(D)\gtrsim Y_y(s)$ 对全部 $D\ge s$ 成立，因 $s/r$ 固定。

按有限段稿取 $l\in[5s/4,7s/4]$ 的共同好面，得
$$
 \boxed{\qquad
      q_y(f-f_l)-q_y(f_D-f_l)
                         \le C\,g_s/\log(D/s)
                                      \qquad(D\ge C_0s).
           \qquad}                                                 \tag{4}
$$
这里的 $f_l,f_D$ 均改以 $y$ 为心。若 $f$ 中各点的剂量很大部分都发生在远小于 $s$ 的尺度，(3) 仍对真实磁荷成立，不保证 $g_s|f_s|$ 的固定正下盖。

## 用最低点的磁单位计更小的盒

(2) 次行还有以下加强。对任意固定 $A$，
$$
       \boxed{\qquad
          \sup_{|y-x|_\infty\le A r} g_r J(f|_{Q_{\epsilon r}(y)})
                  \longrightarrow0\qquad(\epsilon\downarrow0).
              \qquad}                                              \tag{5}
$$
上极限对上述全部体窗及所选尺度一致。否则有固定 $\eta>0$ 使半宽 $\epsilon r$ 处的磁荷至少 $\eta/g_r$。取固定 $a\in(0,1/4)$ 充分小，$[\epsilon r,a r]$ 上 $T_y\ge K$。按 (1) 有 $Y_y(\epsilon r)\lesssim(\epsilon/a)^\xi Y_y(a r)$，而 $Y_y(a r)\lesssim_a Y_y(r)$。这再次违背最低半径的选择。注意 (5) 中用的是 $g_r$。
