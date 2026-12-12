# 去掉不改变整面压强的平移差

Lacia，`ising-trace`。取[固定面函数](density.md)、[有限力原函数 (1)–(4)](primitive.md)、[真迹与横面和的精确常数 (3)](area.md)、[一侧检出 (3)](test.md)及上游候选。后文以这一步处理零场压强的有限二次响应。全部使用临界自由态。

## 只保留迹

以第三坐标作时间，$\xi$ 为零层。对原格局部读数 $A$ 写 $m_t(A)=E[A(0,t)\mid\xi]$。记
$$
 \begin{gathered}
      W=-3\sum_i\delta_i B_{i3},\qquad
      w_t=m_t(W),\qquad
      f=\sum_{s\ge2} s m_s(D),\\
      L_s=-2\sum_{j\ge0} w_{s+1+2j},\qquad
      g=\frac{l_D}2\sum_{s\ge2} s L_s .
 \end{gathered}                                                       \tag{1}
$$
这是[原函数](primitive.md)沿时间再作带权和，$s=2$ 时第一枚 $W$ 在高度三，支撑仍严格在正半空间。$\delta_i$ 表中心一阶格差。$\|w_t\|_\infty\le C t^{-4}$，因固定 $B$ 的外预测为三次，差分再省一次，见[伸缩 (8) 的第一步](dilation.md)，也可用[一侧检出 (3)](test.md)。因此 (1) 的级数一致绝对收敛。两函数都翻号偶、均值零。

由 $B_{33}=-2D/(3l_D)$，
$$
          \frac{l_D}2 L_s=m_s(D)
              +3l_D\sum_{i=1}^2\sum_{j\ge0}\delta_i
                                      m_{s+1+2j}(B_{i3}).           \tag{2}
$$
竖向和是同奇偶的中心差望远镜。双重级数在格差后可绝对求和。故 $g-f$ 是有限个水平平移差之和的**一致极限**。特别对任一水平平移不变概率 $\nu$，有 $\nu f=\nu g$；在面积归一的对数矩母函数中两者也给同一个极限。证明只须先留有限项，再沿方形求和使每项只剩边界，最后在面积单位下用一致尾。

## 近似及相关

取 $K(t,y)=-E[W(0,0)W(y,t)]$，记
$$
     C^0(n,y)=4\sum_{k\ge1}k\,K(n+2k,y)\quad (n\ge4).
$$
依反射及[横面稿 (3)](area.md)的同一望远镜（这里直接从 $n+2$ 起），有
$$
 \boxed{\begin{aligned}
      U_g(y):=E[g\,\tau_y g]&=
                      \frac{l_D^2}4\sum_{s,t\ge2}st\, C^0(s+t,y),\\
              \sum_y C^0(n,y)&=\frac4{l_D^2}S_D(n).
 \end{aligned}}                                                       \tag{3}
$$
第二行取各固定 $n$，级数绝对收敛。为核对初值，$\sum_y K(l,y)=4\delta_l^2 S_D(l)/l_D^2$，$l\ge6$，故只出现高度至少四的横面和，固定有限时间的接触未被带入。第一行 $w$ 的配对将时间相加，$W$ 关于第三镜为奇，恰给 $K$。

令 $\Psi_l=E[g\mid \xi_l]$，$\xi_l$ 读零层半径 $l$ 的方片。令 $Q_l$ 读三维开盒外。则
$$
 \|g-\Psi_l\|_\infty+\|Q_l g\|_\infty\le C/l .
                                                                    \tag{4}
$$
若 $V_\infty=\sup_R V_R<\infty$，(4) 为 $o(1/l)$。下面同时给出这两个断言，不需 07。

设 $a_t=t^4\|Q_{c t}W\|_\infty$，固定小 $c>0$，有限个小 $t$ 用裸模板。$a_t$ 有界。若 $V_\infty<\infty$，则由[面信息 (1)](fisher.md)有 $\sum_{n\gg1}n^5 C_{\rm tr}(n,0)<\infty$，故转移单调性给 $n^6 C_{\rm tr}(n,0)\to0$。再由[原函数 (2)](primitive.md)正和及 $K(t,0)$ 的转移单调性，用 $n\asymp t/2$、$k$ 取一段长正比于 $t$ 的区间，得 $t^8 K(t,0)\to0$。于是[一侧检出 (3)](test.md)及其后的外预测提强给 $a_t\to0$。

给定 $\xi$ 时可将 $W$ 换成同中心 $c t$ 的小壳代表。故 $\|w_t\|_\infty\le a_t t^{-4}$。由[线性改键 (2)](fisher.md)的同一赔率证明，
$$
       \|w_t-E[w_t\mid \xi_l]\|_\infty
             \le C a_t t^{-4}\min(1,(t/l)^p),\qquad p>1 .
$$
对 $Q_l w_t$，$Q_l$ 的外资料不止在平面上，不能直接将 $w_t$ 改回 $W$。当 $t\ll l$，先将 $w_t$ 按水平面半径 $r=C_0 t,2C_0t,\ldots$ 分成相邻条件均值的差，首项取第一张方片。每项翻号偶且中心化，振幅至多 $C a_t t^{-4}(t/r)^p$。每个 $r\ll l$ 的近项由[偶混合 (2)–(3)][even]再付 $(r/l)^{p'}$，$p'>1$。故 $\|Q_l w_t\|_\infty$ 有同型上盖，幂取严格介于一和 $\min(p,p')$ 之间。按 (1) 将这些上盖以 $O(t^2)$ 为权求和得 (4)。若 $a_t\to0$，先留固定初段再对尾部取小常数，得小量。

## 绝对磁化率

由[原函数 (2)–(3)](primitive.md)及[径向余幂 (3)](sum.md)，以 $d=(n^2+|y|^2)^{1/2}$，有
$$
             C^0(n,y)=C_{\rm tr}(\lfloor d\rfloor,0)
                                       +O(d^{-6-\epsilon}).         \tag{5}
$$
两边起始高度相差固定常数，按径向插值的一阶上盖或对 $K$ 的和改权都只多一次衰减。有限例外可放大常数。于是 $|U_g(y)|\lesssim(1+|y|)^{-2}$，其负部绝对可和，而且
$$
 \begin{aligned}
    \sum_{M\le |y|<N}U_g(y)
         &=\frac{\pi l_D^2}{48}\mathcal S(M,N)+O(1),\\
    V_\infty<\infty\ &\Longleftrightarrow\
              \sum_y |U_g(y)|<\infty,\qquad
              \sum_y U_g(y)=V_\infty \quad(V_\infty<\infty).
 \end{aligned}                                                       \tag{6}
$$
第一行用[平面密度 (4)](density.md)的同一分界交换，以及 (3)。当 $V_\infty<\infty$，由 (5) 的径向正主项和可和余项，
$\sum_{n\ge4,y} n^3 |C^0(n,y)|<\infty$，故可在 (3) 换序。反向由第一行。特别 $V_\infty$ 恰是这份修正后密度的零频磁化率。用 $f$ 本身的方片方差只已有有界端点，不能由此强说极限常数完全相同。

[even]: ../20261211-tangent-uniqueness/thermal/even.md
