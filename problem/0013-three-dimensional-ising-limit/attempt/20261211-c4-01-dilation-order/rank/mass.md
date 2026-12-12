# 总质量归一的磁谱端与首根附近的排名

ising-01 · Lacia。候选。合并[极值紧列 (1)](tight.md)、[正背景删图预算 (2)](../audit/tilt.md)、[紧列替换 (7)](../audit/tight.md)与[标量移动谱 (1)](../audit/scalar.md)。另有一条独立排除紧列的方法，见[曲线预算 (1)、(4)](../check/pressure.md)及[紧列复合 (2)–(7)](../check/atom.md)。上游原格和切线估计按所引状态使用。下文给出首根附近任意窄区间的版本，并说明何时只需第一根的单位。

## 量词与结论

$X,Y$ 为题定三维模型的两枚磁切线的正倍数，假定二点平方根在全尺度上双向可比。在[截顶稿](../covariance/cap.md)中记
$$
 M(c)=\sup_{f,j\,:\,F_Y(f)\le c\lambda_{j,Y}(f)}
          \frac{\lambda_{j,X}(f)}{\lambda_{j,Y}(f)},\qquad
 a=M(1),\quad b=\sup_f F_Y(f)/F_X(f),\qquad ab>1.
$$
这里 $f$ 为任意非负非零光滑紧支体窗，$F=\lambda_1$，$c=\infty$ 表全部排名。先选定一个 $c$。用以下任一条件，
$$
 \begin{array}{ll}
       1<c\le\infty, &\text{或}\\
       c=1,\quad\displaystyle\liminf_{\epsilon\downarrow0}
       \frac{M(1+\epsilon)/a-1}{\epsilon}=0 .
 \end{array}                                                       \tag{1}
$$
宏观场换为 $X/M(c),Y$。$(Z,W)$ 为这两个场在共同尺度趋零时以同一正单位取得的非零极限对，允许共同平移、伸缩、换正单位及非零闭包。参见[短距传递 (1)](transfer.md)的记法。$v$ 遍历非零、非负、有界紧支体窗，$F_W(v)\le1$。则 $F_Z(v)\le1$ 且有
$$
 \boxed{\begin{aligned}
  &\lim_{\delta\downarrow0}\sup_{Z,W,v}
            \frac{\eta_{Z,v}([1-\delta,1])}{|v|}=0,\\
  &\lim_{k\to\infty}\sup_{Z,W,v}
            \frac{P_{2k+1,Z}(v)}{|v|}=0,\\
  &\lim_{t\uparrow1}\sup_{Z,W,v}
            \frac{(1-t)^{l+1}}{|v|}
                       \frac{d^l}{dt^l}J_Z(t v)=0
                                  \qquad (l=0,1,2,\ldots).
 \end{aligned}}                                                     \tag{2}
$$
$|v|$ 为总质量，$\eta$ 及 $P_{2k+1}$ 见[支撑归一稿 (1)](../walk/silent.md)。在[固定测度稿](../walk/charge.md)意义下，(2) 也适用于非空非负紧支测度。各行的上确界对固定宏观场对与固定 $c$ 取，不主张对 $ab\downarrow1$ 或 $c\downarrow1$ 一致。

## 只需在一列截顶值上控制增量

若 $M(c)>a$，则 $F_Z\le (a/M(c))F_W$，由单腿正分式 (2) 立即成立。余下情形把 $X$ 除以 $a$，重记为 $X$。于是 $a=1$，$b>1$，且必存在一列
$$
             \epsilon_j\downarrow0,\qquad
                  m_j=M(1+\epsilon_j)=1+o(\epsilon_j).            \tag{3}
$$
当 $c>1$ 时在 $(1,c)$ 上 $M=1$。对共同短距对始终有
$$
        F_Z\le F_W,\qquad
        J_Z(h)\le J_W(h)\quad(F_W(h)<1,\ h\ge0).                  \tag{4}
$$
第二式可由[首根代换][first]给出，或将[截顶稿 (5)](../covariance/cap.md)对 $X/m_j,Y$ 送极限。若一枚光滑正窗 $h$ 满足
$$
 \begin{gathered}
     F_W(h)<1+\epsilon_j,\qquad k_{Z/m_j}(h)=k_W(h)=1,\\
            -J_W(h)>J_W(h/(1+\epsilon_j)),
 \end{gathered}
$$
其中两份计数均在非根处，则[截顶稿 (3)](../covariance/cap.md)用所有反向宏观首根给
$$
                   J_Z(h/m_j)\le b J_W(h) .                       \tag{5}
$$
此处 $J_{Z/m_j}(h)=m_j J_Z(h/m_j)$，反向首根常数同乘 $m_j$，故恰好约去。两场单位和空间坐标的共同更换保持这些不等式，严格的使用条件使它们可传到非零极限对。以下不需要第二根之间的跨场序。

## 假想端点原子

若 (2) 首行失败，由[谱端稿 (1)](endpoint.md)与[极值紧列 (1)](tight.md)取总质量为一、$g_Z(1)=1$ 且空间紧的反证列。取子窗时只用 $F_W\le1$ 的遗传性。在[紧列替换 (2)–(7)](../audit/tight.md)中，固定盒的两场排序、有效输入的排序和最后的磁荷排序均只用 (4)。其余为单场估计。因此有 $p>0$，对任意足够小的固定 $\eta>0$，可得光滑窗列
$$
        f_i=h_i+e_i,\qquad F_{W_i}(f_i)\le1,\qquad
            |f_i|\le C_\eta,\quad |e_i|\le\eta ,
$$
满足[背景预算 (1)](../audit/tilt.md)的紧支与局部小窗条件于 $h_i$，并有
$$
     p_U=\lim_{t\uparrow1}\lim_i(1-t)J_{U_i}(t f_i),\qquad
                               p_W\ge p_Z\ge p,\qquad U=Z,W .
$$
使用[标量移动谱 (1)–(3)](../audit/scalar.md)。可先在两侧取使该稿 (2) 的有理参数极限存在的同一子列，所得 $\psi_U$ 唯一确定两份有限谱。特别地，两侧各有
$$
     0<\alpha_U\le1,\qquad 0\le p_{0,U}\le\eta,\qquad
                           p_{1,U}=p_U-p_{0,U}>0 .
$$
给定任意 $R>1$，可令 $s_j=\epsilon_j/R$，再按 $s_j$ 选择 $i=i_j$ 足够大，得到该稿 (1)，即
$$
     s_j J_{U_i}\left(\frac{f_i+\zeta s_j h_i}{1+s_j u}\right)
              \longrightarrow B_U^\zeta(u)
              :=\frac{p_{0,U}}u+\frac{p_{1,U}}{u-\zeta\alpha_U}
         \quad(\zeta=\pm1,\ u>0,\ u\ne\zeta\alpha_U).              \tag{6}
$$
事实上该稿 (2) 先送 $i\to\infty$ 再送 $s\downarrow0$，故任意预设 $s_j\downarrow0$ 均能实现其中有限表的对角选取；对各张表可先让 $j$ 充分大。两份极限谱由 $\psi_U$ 的矩确定，不依赖 $R$。正扰动时倒根最前两位分别为 $1+s_j\alpha_U+o(s_j)$ 和至多 $1+o(s_j)$。因此 (6) 也对趋于上述 $u$ 的参数列成立，正扰动的计数为 $\mathbf1_{u<\alpha_U}$。由 (4) 有 $\alpha_Z\le\alpha_W$。

## 穿过一枚根

取 $0<\kappa<1$，再取 $\eta<p/2$ 充分小，使
$$
                  b\left(\frac1{1+\kappa}
                             -\frac{4\eta}{\kappa p}\right)
                           >\frac1{1-\kappa}.
$$
先定好 $\kappa,\eta$ 和两份谱，再取 $u=\kappa\alpha_Z$。负扰动有 $B_Z^-(u)\le B_W^-(u)$，由 (4) 得到。故
$$
    -B_W^+(u)\ \ge\ \frac{p_{1,Z}}{\alpha_Z}
                   \left(\frac1{1+\kappa}-\frac{4\eta}{\kappa p}\right)
                     >0,\qquad
    -B_Z^+(u)\le \frac{p_{1,Z}}{(1-\kappa)\alpha_Z}.
$$
确实 $p_{1,W}/\alpha_W\ge p_{1,Z}/((1+\kappa)\alpha_Z)-\eta/u$，再扣掉静止部分至多 $\eta/u$。现在将 $R$ 取得充分大，使 $B_W^+(u+R)<-B_W^+(u)$。

在 (5) 取 $h=(f_i+s_jh_i)/(1+s_j u)$。因 $F_W(h)\le1+s_j<1+\epsilon_j$，截顶有余量。除以 $m_j$ 只把 (6) 中 $u$ 改成 $u+o(1)$，除以 $1+\epsilon_j$ 则把 $u$ 改成 $u+R+o(1)$。所以两侧计数恰为一，且 (5) 的磁荷前提也成立。将 (5) 乘 $s_j$ 送极限得 $-B_Z^+(u)\ge-b B_W^+(u)$，矛盾。由此得 (2) 首行。

## 谱与导数

其余各式把 $\lambda^{2k}$ 和正分式核关于剂量的导数在 $1-\delta$ 处分段即可。确实
$$
 \frac{t}{1-\lambda^2t^2}
    =\tfrac12\left(\frac t{1-\lambda t}+\frac t{1+\lambda t}\right).
$$
对各固定 $l$，乘 $(1-t)^{l+1}$ 后的 $l$ 阶导数在全谱一致有界，在 $[0,1-\delta]$ 一致趋零。反向只需读 $l=0$ 或用 $P_{2k+1,Z}/|v|$ 控制 $[1-1/(2k),1]$ 的质量比例。紧支测度按两场共同磨光，$F_W$ 不增、质量不变，先传每个固定阶的系数，再应用谱界。这样得到同一上盖。

特别地，若首根单位下能找出小侧的总质量端点原子，则 $M$ 在一的右下导数严格为正，即使没有固定形状的首根取等。这里的无原子尚未给出一致的指数衰减。微小权重仍能决定首根，(2) 单独不推出 Comparator C。

[first]: ../../20261211-scale-rigidity/zero/ultraviolet.md
