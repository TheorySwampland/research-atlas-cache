# 两个直径圆盘给出无鬼点条件的逐项协方差比较

Lacia，`ising-c4-01`。使用 ising-c4-09 [删键输运 (5)、(7)–(9)](../../20261211-ising-c4-09/deform/transport.md) 的正实部函数及零处一次齐次极限，另用 [t13t 双流删图 (2)–(3)](../../20261211-conformal-locality/choice/magnetic/delete.md)。新步骤是对同一键的两个因子各施一次半平面 Schwarz–Pick，再对两圆盘的乘积取实部。候选，待独立审读。

## 结论

有限零场铁磁图，$J\ge0$。实向量 $h\ge0,w$，$h_j=0$ 时要求 $w_j=0$。记
$$
              z=h+i w,\qquad
           u_j=h_j+w_j^2/h_j,\qquad b_j=u_j/\sqrt8,
$$
两场都零的坐标置 $u_j=b_j=0$。虚部 $w$ 可任意混号。采用[鬼点稿](ghost.md)的 $G_{ij},m_i,Q_{ij},\Gamma_{ij}$，$G_{ij}$ 是零场二点。则不要求有任何首根余量就有
$$
     \boxed{\quad
       \Re Q_{ij}(z)\ge
         G_{ij}-\tfrac12\operatorname{Cov}_0
                           (\sigma_i\sigma_j,(b\cdot\sigma)^2).
      \quad}                                                      \tag{1}
$$
若 $b$ 在非负首根前，记 $C(b)=\Gamma(i b)$，则
$$
   \boxed{\qquad
          \Re Q_{ij}(z)\ge Q_{ij}(i b),\qquad
          |\Gamma_{ij}(z)|\le C_{ij}(b).
   \qquad}                                                       \tag{2}
$$
不要求 $|w|$ 在首根前。若 $v\ge |w|$ 在首根前且
$$
            (\sqrt2-1)v_j\le h_j\le(\sqrt2+1)v_j
                       \qquad\text{逐站},                         \tag{3}
$$
则 $b\le v$，故 (2) 直接给目标 $|\Gamma_{ij}(h+i w)|\le C_{ij}(v)$。这里每站的比例可不同，不要求加鬼图在首根前。整体反号和共轭允许 $h$ 整组非正。一般有号实场仍未处理。

## 边界 Schwarz–Pick

令 $F$ 在各坐标实部严格正的积域全纯，$\Re F\ge0$，在正实向量取实值。若 $u>0$ 且
$$
                    F(\epsilon u)/\epsilon\longrightarrow A
                        \qquad (\epsilon\downarrow0)
$$
为有限实数，则在上述 $z=h+i w$、$h>0$ 处有
$$
                        |F(z)|^2\le A\Re F(z).                   \tag{4}
$$
事实上 $F$ 恒零时显然，否则实部严格正。将各右半平面映到单位盘，以 $\epsilon u$ 及 $F(\epsilon u)$ 分别为输入和输出的中心。沿连接中心与给定点的复直线使用 Schwarz 引理，得到
$$
 \left|\frac{F(z)-F(\epsilon u)}{F(z)+F(\epsilon u)}\right|^2
         \le \max_j\left|\frac{z_j-\epsilon u_j}{z_j+\epsilon u_j}\right|^2 .
$$
用一减两边并除以 $4\epsilon$，右侧对应量是
$\min_j h_j u_j/|z_j+\epsilon u_j|^2\to1$，因为 $h_j u_j=|z_j|^2$。取极限得 (4)。

## 同一键的两个因子

设 $i\ne j$。正实部积域内
$$
             Q_{ij}(z)-G_{ij}=m_j(z) B_{ij}(z),\qquad
             B_{ij}(z)=\frac{Q_{ij}(z)-G_{ij}}{m_j(z)} .
$$
前者 $m_j$ 由 Lee–Yang 有正实部，后者 $B_{ij}$ 的实部非负，用 [09 端删键输运 (5)、(7)](../../20261211-ising-c4-09/deform/transport.md)。两者在 $\epsilon u$ 的一次系数分别为
$$
        A=(Gu)_j,\qquad
        D=\frac{\operatorname{Cov}_0(\sigma_i\sigma_j,
                         (u\cdot\sigma)^2)}{2(Gu)_j}.
$$
第二项是方向极限，未把它当作对 $u$ 的线性泛函。由 (4)，$m_j$ 和 $B_{ij}$ 分别在直径为 $[0,A]$ 和 $[0,D]$ 的闭圆盘中。

若 $|x|^2\le A\Re x$、$|y|^2\le D\Re y$，则
$$
    \Re(x y)\ge \tfrac D2(\Re x-|x|)
      \ge \tfrac D2 (|x|^2/A-|x|)\ge- AD/8 .
$$
$A=0$ 时直接取零。应用于同一键并用 $b=u/\sqrt8$ 即得 (1)。若 $i=j$，(1) 等号。零实部站按 $h_j\downarrow0$、$w_j=0$ 逼近。$M(z)\ne0$ 也可直接由 [09 端模比较 (1)](../../20261211-ising-c4-09/deform/modulus.md) 在各非零实场分量的严格 Lee–Yang 输入得到，或对每个连通分量分别考察。无实场分量的虚场也为零。

## 逐边积分和删根

在 $b$ 首根前时，$G_{ij}-Q_{ij}(i b)$ 的 Taylor 系数非负，二次项恰为 (1) 中的扣量，见 [t13t 删图稿 (2)–(3)](../../20261211-conformal-locality/choice/magnetic/delete.md)。故 (2) 第一项成立，且对所有弱图同时成立。记 $M$ 为归一 Laplace 变换。对每条铁磁键，(2) 的第一项正是
$$
      \partial_{J_{ij}}\left(\log |M(z)|-\log M(i b)\right)\ge0.
$$
补孤站时同样非减，因为
$$
 |\cosh(h_j+i w_j)|^2-\cos^2 b_j
        =\sinh^2 h_j-\sin^2 w_j+\sin^2 b_j\ge0 .
$$
当 $|w_j|\le b_j<\pi/2$ 时直接成立，否则用 $\sin^2 |w_j|-\sin^2 b_j\le w_j^2-b_j^2$，再用
$$
                     h_j^2+b_j^2-w_j^2
                       =\frac{(3h_j^2-w_j^2)^2}{8h_j^2}\ge0 .
$$
零站按连续性。因此对每个删图 $D$ 有
$$
       |M_D(z)/M_G(z)|\le M_D(i b)/M_G(i b) .
$$
在协方差的双流删根和中取模，即得 (2)。条件 (3) 给 $h_j+w_j^2/h_j\le\sqrt8 v_j$，故最后的比较亦成立。

## 切线使用

固定实际磁切线和非负探测窗。若有光滑紧支非负窗 $v$ 满足 (3)、$|w|\le v$ 且 $v$ 在首根前，格胞积分保持这些条件。故沿[鬼点稿末节](ghost.md)的共同定标传到切线。在更一般的 (2) 中，可取任意光滑非负上盖 $b'$ 在首根前、$h^2+w^2\le\sqrt8\,h b'$，由 $\big(\int w\big)^2\le\int h\int (w^2/h)$ 可知格胞上也满足。切线实际输入处的配分非零性还可由上述逐边积分从空图得到 $|M(z)|\ge M(i b')>0$。无额外鬼点要求。

## 不要求首根余量的另一种结论

给定同样的 $h,w,b$，对连通探测对，以 $D$ 表零场双流删根图，概率权按[鬼点稿末式](ghost.md)的 $w^G_{ij}/G_{ij}$。则
$$
   \boxed{\quad |\Gamma_{ij}(h+i w)|\le
        G_{ij} E_D\exp\{(G-G_D)(b,b)\}.\quad}                       \tag{5}
$$
这里 $b$ 的强度任意。证明由 (1) 得
$$
    \partial_{J_{ij}} \left[\log|M(z)|+G(b,b)/2\right]\ge0 .
$$
补入一枚孤站仍使方括号非减。事实上令 $z=h+i w$ 暂表单站。由 (4) 应用于 $\tanh$，$\tanh(t z)$ 在直径为 $[0,t u]$ 的闭圆盘中。故
$$
       \frac d{dt}\log|\cosh(t z)|=\Re[z\tanh(tz)]
                       \ge -\tfrac12 t u(|z|-h)\ge -t b^2 .
$$
末步用 $4(|z|-h)\le|z|^2/h=u$，等价于 $(|z|-2h)^2\ge0$。从零积分即得。因而 $|M_D(z)/M_G(z)|^2\le e^{(G-G_D)(b,b)}$。逐项删根证明 (5)。若 $b$ 在首根前，右端不超过 $C_{ij}(b)$，因为删图对数比的二次项就是 $(G-G_D)(b,b)/2$，高阶项非负。

## 平移基点

另一种不要求 $h,v$ 比例受限的情形是 $h,v\ge0$、$v+h/2$ 在原图首根前。此时
$$
             |\Gamma_{ij}(h+i v)|\le C_{ij}(v+h/2).                \tag{6}
$$
先取 $h,v>0$。对 $B=B_{ij}$ 写 $B(i v)=iU(v)$，$B(h+i v)=X+iY$。由[输运稿 (5)–(8)](../../20261211-ising-c4-09/deform/transport.md)，$U\ge0$、$D U(v)[h]=A\ge0$。沿 $i v+t h$ 的右半平面，对 $B-iU(v)$ 在边界零用 (4) 的一变量证明，得 $|B(h+i v)-iU(v)|^2\le A X$。原证明中中心值虽可非实，但实部除以 $\epsilon$ 趋于 $A$，虚部趋于零，分母用 $F(z)+\overline{F(\epsilon)}$ 即可。若 $B$ 恒为虚常数，结论直接成立。

写 $m_j(h+i v)=x+i y$、$q=q_j(v)$。有 $x\ge0,0\le y\le q$，且 $G_{ij}-Q_{ij}(i v)=q U(v)$。故
$$
 \begin{aligned}
  \Re Q_{ij}(h+i v)-Q_{ij}(i v)
     &\ge (q-y)U-\tfrac12 A(|m_j|-x)\\
     &\ge -\tfrac12 q A
       \ge -\tfrac12 D_v[G_{ij}-Q_{ij}(i v)][h] .
 \end{aligned}
$$
由非负系数，右端至少为 $Q_{ij}(i(v+h/2))-Q_{ij}(i v)$。补孤站时虚角从 $v$ 增至 $v+h/2$ 只会使余弦下降，故同样逐边积分删根得到 (6)。非严格正坐标用连续性传递。此式也可沿实际切线使用，条件是非负紧支光滑 $h,v$ 且放大后的窗仍在首根前。
