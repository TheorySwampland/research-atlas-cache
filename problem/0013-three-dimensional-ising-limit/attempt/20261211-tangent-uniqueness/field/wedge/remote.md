# 保留光锥指数的离端磁梯度

在一条真实切线上工作，取 $1/2<\alpha\le\beta<3/4$。采用 t16w [磁点的壳代表](../../../20261211-conformal-locality/local/point.md#外侧条件代表)、05 [真面势的截断 (3)–(4)](../../../20261211-ising-c4-05/evolution/sparse.md#一侧位置窗的有界势残差)、[真面梯度](../../../20261211-ising-c4-05/energy/chain.md)、t16x [锐时磁网](../../../20261211-ising-kac-fold/modular/energy.md)及其候选前提。这里 $A$ 是正能量，$P_2$ 是第二方向水平动量，$A\ge |P_2|$。真面梯度 $\nabla$ 的平方积分给 $A$ 的闭型值。只在严格分开的两片之间作估计。

## 结论

取平面磁窗
$$
        U_R=\xi\big(\phi(x_1)\psi(x_2)e^{iR x_2}\big),
         \quad \phi\in C_c^\infty(I),\quad
         \psi\in\mathcal S(\mathbb R),\quad
         \operatorname{supp}\widehat\psi\subset[-1,1].
$$
$R\ge4$，$I$ 为固定有界区间。取非负 $f\in C_c^\infty(\mathbb R^2)$，与 $I\times\mathbb R$ 有正距。存在 $a>0$ 使
$$
 \boxed{\quad
   \|\sqrt f\nabla e^{-t A} U_R\|
       \le C_a e^{-(R-2)t}
                      R^{\,\beta-1+(2/\pi)\arctan(t/a)}
                     \qquad (0<t<a).
 \quad}                                                             \tag{1}
$$
尤其 $0<t\le\min(a/2,1/\log R)$ 时为 $C e^{-Rt} R^{\beta-1}$。整面只靠谱锥的相应上盖为
$C e^{-(R-2)t} R^{\beta-1}(\sqrt R+t^{-1/2})$。这里的离端估计允许高频沿整条无界带，不要求频率窗与位置窗在同一坐标同时紧支。没有据此得到两磁窄条的消失。

## 振荡窗各阶矩

有
$$
             \|U_R\|_{L^p(\pi_X)}\le C_p R^{\beta-1}
                              \qquad (1\le p<\infty).               \tag{2}
$$
这里 $\pi_X$ 是该条切线的平面律。证明时只需 $\beta<1$。取 $p=2l$。把磁矩写成 $2l$ 个平面插入，各槽带 $e^{\pm i R x_{i,2}}$。面迹可先将各点沿法向作窄平均，按 Wick 上盖传至锐面，因为配对中同一平面相对距离的 $-2\beta$ 次幂局部可积。记
$$
       d_i=\min(1,\min_{k\ne i}|x_i-x_k|).
$$
互异处的联合核及只在第 $i$ 槽的任意 $N$ 阶导数的绝对值分别至多
$$
              C\prod_j d_j^{-\beta},
              \qquad C_N d_i^{-N}\prod_j d_j^{-\beta}.
$$
在各自位置取半径 $d_j/8$ 的分离小壳即可，求导时固定当前小壳。以下令 $w(x)=(1+|x|)^{-4}$，各窗及其固定阶导数按此权上盖。

对 $0<h\le1$，在所有 $d_j\le C h$ 处有
$$
           \int \prod_j w(x_j)d_j^{-\beta}\,d^2x_1\cdots d^2x_{2l}
                              \le C_l h^{(2-2\beta)l}.              \tag{3}
$$
对足够小的 $h$，每点连向最近的另一点。忽略距离取等的零测集，每个连通分支有且只有一对相向边，其余是汇入这对的树。先取各边长度的二幂档。除一枚根以外，逐子点积分时，每条树边长度 $r$ 给 $C r^{2-\beta}$，相向边只取一次面积而付两份权，给 $C r^{2-2\beta}$。可从各叶先积，根只用 $w$。对每条边各自求和到 $C h$，因分支数至多 $l$ 即得 (3)。$h$ 有固定下界时可另把没有距离小于一的点当作单根，其余同样求和。

先对 $\max d_i\lesssim1/R$ 用 (3)。在 $\max d_i\asymp h$ 的较大二幂档，选一枚 $d_i\gtrsim h$ 的槽，沿其第二坐标分部 $N$ 次，费用为 (3) 右端再乘 $C_N(Rh)^{-N}$。光滑分割可由各槽
$\prod_{j\ne i}(1-\chi((x_i-x_j)/h))$ 构造，其中 $\chi$ 为近零等于一的光滑径向单调截断。取至少一槽被选中的平滑权，再对相邻两档相减，按第一枚有贡献的槽分割。各阶导数只付 $h^{-1}$ 的相应幂。未求导的其余槽仍可彼此任意近。取 $N>(2-2\beta)l$ 求和即证 (2)。特别四次范数与二次范数有相同的振荡幂。

## 直边上的局部型值

先取有界真面乘子 $C$，只读 $I\times\mathbb R$，令 $C_\delta$ 为对时空平移共轭作半径 $\delta$ 的光滑概率平均，$C_\delta(u)=e^{-iuA}C_\delta e^{iuA}$。取 $a,\delta$ 足够小，使 $|u|\le a$ 时和 $f$ 的支撑仍有固定严格类空间隔。05 真面势的截断证明给一份固定有界的实真面乘子 $W_f$，使
$$
       L_f C_\delta(u)\Omega=[W_f,C_\delta(u)]\Omega ,
                     \qquad L_f=\nabla^* f\nabla .
$$
此处足够用型恒等式。确实实时间应力在 $f$ 处与 $C_\delta(u)$ 对易。真空乘法势在支撑的固定小邻域内的投影部分也与它对易，余下用该稿二幂分解，第一段只用
$\int_0^1 h^{p-2}dh<\infty$，$p>1$ 为严格壁臂幂。若原稿取一侧楔，可将 $f$ 依其在 $I$ 左右分割后各自平移边界。无界带乘子在相应楔的弱闭代数中，亦可用区间穷尽并在涂抹后取极限。

配自身，得
$$
 \begin{aligned}
   \|\sqrt f\nabla e^{-iuA}C_\delta\Omega\|^2
      &\le\|W_f\|_\infty\big(\|C_\delta\Omega\|^2+
                                 \|C_\delta^* C_\delta\Omega\|\big),\\
   \limsup_{\delta\downarrow0}
       \sup_{|u|\le a}\|\sqrt f\nabla e^{-iuA}C_\delta\Omega\|^2
      &\le \|W_f\|_\infty\big(\|C\|_2^2+\|C\|_4^2\big).
 \end{aligned}                                                       \tag{4}
$$
第二项先把两个有界算子都移到同一槽，故右边不含 $u$。再用 $C_\delta\to C$ 强星，$C$ 是真面乘子。这一步避免估计 $C$ 的算子范数或 $C e^{iuA}W_f\Omega$。

## 频带和半圆盘

用 $\chi_0\in C_c^\infty((-2,2))$ 在 $[-1,1]$ 上恒一。将 $U_R$ 作模截断至 $N$，乘子记为 $B_N$。沿第二坐标平移共轭卷积，取乘子 $C_N$ 使
$$
    C_N\Omega=\chi_0(P_2-R) B_N\Omega ,
          \qquad \|C_N\|_p\le C\|U_R\|_p .
$$
水平动量符号如相反，换 $P_2$ 为 $-P_2$。卷积核为固定 Schwartz 函数乘模一相位，故保持带支撑、真面乘法和所给各阶范数上盖。$C_N\Omega$ 及其时空平移涂抹后的向量均支在 $A\ge R-2$。且 $C_N\Omega\to U_R$ 于二次空间，因为原窗已在 $\chi_0=1$ 的频带中。

在右半圆盘 $\Re z>0,\ |z|<a$ 考虑向量值全纯函数
$$
        F(z)=(1+z^2/a^2)e^{(R-2)z}
                        \sqrt f\,\nabla e^{-zA} C_{N,\delta}\Omega .
$$
固定 $N,\delta$ 时连续至边界。直边由 (4) 及 (2) 上盖，固定 $R,N$ 后令 $\delta$ 足够小可取 $C R^{\beta-1}$。圆弧由谱锥有
$$
      \|F(z)\|\le C |1+z^2/a^2|
             (\sqrt R+(\Re z)^{-1/2})\|C_{N,\delta}\Omega\|
                     \le C_a R^{\beta-1/2}.
$$
这里在圆弧上 $|1+z^2/a^2|=2\Re z/a$。实点 $t\in(0,a)$ 所见圆弧的调和测度为 $(4/\pi)\arctan(t/a)$，由 $(a+iz)/(a-iz)$ 送到第一象限即可。对任意连续单位线性泛函使用两常数定理，再取上确界。先送 $\delta\downarrow0$，再送 $N\to\infty$，在固定 $t>0$ 时由 $\nabla e^{-tA}$ 有界即可。所得正是 (1)。不曾把锐时未磨光磁窗断言成全局能量型域向量。
