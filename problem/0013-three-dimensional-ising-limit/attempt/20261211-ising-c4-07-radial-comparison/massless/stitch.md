# 窄角响应的全部旁观分量拼成同一条射线

采用[粒子稿](particle.md)、[普通角空间 (1)–(3)](ordinary.md)的条件。这里没有全局真空放大的假设。结论只针对能投到普通角空间的响应，逐角求范数时可能另有看不到的余量。

## 命题

取 $r\in\mathbb Q$，保留[普通角空间](ordinary.md)的记号。令
$$
    \mathcal S=\bigcap_{r\in\mathbb Q}\ker(D_r-D_0)\quad
                          \text{于 }\ \mathcal K=L^2(I;\mathcal L).
$$
核表示两个强对易量的相等谱片。$\mathcal S$ 约化 $\mathfrak B_I$、全部物理平移和所有第 $r$ 轴光线荷。在 $\mathcal L_I$ 中按 $t$ 取[粒子稿 (1)–(2)](particle.md)沿 $n(t)$ 的响应空间 $\mathcal J_I$。则
$$
 \boxed{\begin{aligned}
   \overline{V^*\mathcal J_I}&\subset\mathcal S,\\
   P_{\rm loc}&=P-D_0d\quad\text{在 }\mathcal S
                            \text{ 有闭前向锥谱},\\
   \overline{V^*\mathcal J_I}
       &\subset \mathbf1_{\{P_{\rm loc}^2=0,\ P_{\rm loc}\ne0\}}
                                                          \mathcal S .
 \end{aligned}}                                                     \tag{1}
$$
$P_{\rm loc}$ 与 $P$ 实现 $\mathfrak B_I$ 的同一平移作用。最后一行的子空间约化第零轴 $H_{0,g}$，其上
$$
             H_{0,g}=l g(y),\qquad
              P_{\rm loc}=l d+q e(t)+\frac{q^2}{2l} n(t) ,
                       \qquad l>0,\quad q=-i\partial_y             \tag{2}
$$
在[粒子稿](particle.md)的一个约化子空间的酉等价意义。因而若 $V^*\mathcal J_I$ 非零，这里有带非真空局域检验的正范数零质量态。这里没有先给出 Lorentz 群在 $\mathcal S$ 上的强连续实现。

## 约化子空间

按 $t$ 积分的 $\mathcal J_I$ 是[粒子稿](particle.md)的模型空间，容许固定角函数乘固定源和剖面的有限和再闭包。每个 $t$ 的窄角源均用同一枚 $W_\delta$，沿 $n(t)$ 的零旋转换元在有界 $t$ 段有公共支撑和上盖。故由[窄角 (1)](ray.md)及支配收敛，模型内积和酉作用逐项传到 $\mathcal L_I$。这里 $d\cdot n(t)=1$，故无额外比例。

$V^*|_{\mathcal J_I}$ 交织第零轴的光线荷、角乘法和物理平移，由[角频稿末段](angle.md#在序列空间中的推论)及[粒子稿 (2)](particle.md)。对该收缩作极分解，得到其初始支撑与 $\mathcal R=\overline{V^*\mathcal J_I}$ 的酉等价，仍交织上述有界演算与伴随。故在 $\mathcal R$ 上有第零轴模型
$$
   Q_0=l,\qquad D_0=\beta,\qquad
      b_r=\beta+l\left(1-\frac{r q}{2l}\right)^2 .                  \tag{3}
$$
最后一项由 $n(t)\cdot n(t+r)=r^2/2$ 与 $e(t)\cdot n(t+r)=-r$ 得出。特别 $\mathcal R$ 约化 $q=k_0$。$e^{ic l y}$ 也保持 $\mathcal R$，因为它是 $e^{ic H_{0,y f_R}}$ 在模型上的强极限。它令 $q$ 平移 $c l$，保留 $l,\beta$。在此没有假设其它 $D_r$ 保持 $\mathcal R$。

## 其它方向的上盖

对每个固定 $r\ne0$，
$$
                  \mathcal R\subset\mathbf1_{\{D_r\le D_0\}}\mathcal K .
                                                                    \tag{4}
$$
取 $\epsilon>0$。投影 $F=\mathbf1_{\{D_r>D_0+\epsilon\}}$ 与所有第零轴有界相位对易，由[普通角空间 (2)](ordinary.md)。因此对任意 $w\in\mathcal R$，
$$
            \|F w\|=\|F e^{ic l y}w\|.
$$
这是先把 $l y$ 截成 $H_{0,y f_R}$ 再在 $\mathcal R$ 上取极限，并不需要 $F w$ 在 $\mathcal R$。若先将 $w$ 取在 $l(1-r(q/l+c)/2)^2\le\epsilon$ 的模型谱片，则 $e^{ic l y}w$ 在 $b_r-D_0\le\epsilon$ 上。由于 $D_r\le b_r$，故右边为零。让 $c$ 遍历有理数，这些谱片覆盖 $l>0$ 的全空间。送 $\epsilon\downarrow0$ 得 (4)。

## 凸性给反向

在物理平移、全部有理 $r$ 的 $D_r$ 及角乘法的联合谱上读任意 $w\in\mathcal R$ 的标量测度。由 (3)、(4)，几乎每点有
$$
             Q_r=l\left(1-\frac{r q}{2l}\right)^2+\beta-D_r ,
                    \qquad 0\le D_r\le\beta,\qquad D_0=\beta       \tag{5}
$$
对所有有理 $r$ 同时成立。尽管 $\mathcal R$ 未知是否约化 $D_r$，(3) 作为不含 $D_r$ 的关系已确定 $b_r$ 这一部分的联合谱。由[普通角空间 (3)](ordinary.md)，$\sqrt{Q_r}$ 关于有理 $r$ 凸。

若 $q\ne0$，在背向根 $r_*=2l/q$、由 $0$ 起的射线上，
$$
       \sqrt{Q_r}\ \ge\ \sqrt l\left(1-\frac{r q}{2l}\right).
$$
差为非负凸函数，在零点取零，且由 (5) 在该射线的无穷端趋零。用零点和任意远有理点间的弦即知此差恒零。因此 $D_r=D_0$ 在 $rq<0$ 时成立。最后对 $w$ 使用上节相位 $e^{ic l y}$，对每个指定的 $r\ne0$ 先截到 $r(q+cl)<0$ 的谱片，再用 $c$ 遍历有理数。投影 $\mathbf1_{\{D_r\ne D_0\}}$ 与截断相位对易，故 $D_r=D_0$ 在 $\mathcal R$ 上无条件成立。这证明第一行 (1)。

## 正能与局域检验

由[普通角空间 (2)](ordinary.md)，$\mathcal S$ 的约化性成立。$D_0$ 与局域代数、平移及角坐标对易，故 $P-D_0d$ 确实实现同一自同构群。对每个有理 $r$，其与 $n(t+r)$ 的内积等于 $Q_r\ge0$。对每个 $t$，这些射线在所有未来零方向中稠密，故谱在闭前向锥内。由 (3) 及模型平移得 (2)，$l>0$ 给非零零质量。

若 $\mathcal R\ne0$，任取非零模型波 $w$，可先作物理能量截断使其仍非零。存在横频离零紧支的 $g$ 使 $l g(y)w\ne0$，取任意非零这类解析窗即可。由[普通角空间](ordinary.md#交换)的能带夹取和分格逼近，若所有固定的紧类空转移应力都消去 $w$，则 $H_{0,g}$ 也消去它。这与 (2) 矛盾。此处实际测试可用一枚固定 Schwartz 应力及角乘法，且该应力的两端能带夹取由局域列的有界磨光版本逼近。这些应力在通常物理真空上为零。

## 边界

(1) 的推论是，只要能在这种局域列表示中排除带非真空局域检验的零质量谱，就能消去普通角平均窄波响应。由[外部正规稿](exterior.md)可见，若在完整磁网中已经得到两个分离圆盘的外部正规性，并使应力作用与该磁网表示相容，便足够。仅有有界菱形上的正规性还不能替代该条件。即使 $\mathcal R=0$，也还须处理先积范数再取极限的[整面窄管](../metric/tube.md)，不能靠 (1) 单独消除所有原子。
