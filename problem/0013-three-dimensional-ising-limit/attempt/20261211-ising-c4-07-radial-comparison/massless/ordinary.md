# 普通角空间中的局域荷与旁观荷

采用[角频尾](angle.md)、[逃逸荷](tail.md)的前提和记号。$\mathcal L$ 是普通能量紧序列空间。为同时处理许多轴，固定 $n_0,d,e$ 如[粒子稿](particle.md)，改用零旋转参数
$$
     n(t)=n_0+t e+\tfrac12t^2d,\qquad
     e(t)=e+t d,\qquad d\cdot n(t)=1 .
$$
在一枚有界开段 $I$ 上使用
$$
         \mathcal K=L^2(I;\mathcal L),\qquad
         V:\mathcal K\longrightarrow\mathcal L_I ,
$$
$V$ 是[角频稿末段](angle.md#在序列空间中的推论)的嵌入。对每个固定实 $r$，$n(t+r)$ 只在紧角段上，标准角坐标与 $t$ 相差光滑换元和光向尺度，横轴只多一份光向位移，故[角频稿](angle.md)的约化适用。角变量只按 $dt$ 积分。在 $\mathcal K$ 上记
$$
 \begin{aligned}
  b_r&=P\cdot n(t+r),\qquad k_r=-P\cdot e(t+r),\qquad a=P\cdot d,\\
  H_{r,g}&=V^*H'_{n(t+r),g}V,\qquad
  Q_r=\mathrm{s}\!-\!\lim_{R\to\infty} H_{r,f_R},\qquad
                 D_r=b_r-Q_r .
 \end{aligned}                                                      \tag{1}
$$
总量按共同上有界的 $b_r$ 带定义。$f_R$ 沿用[逃逸稿](tail.md)的单调截断。这里 $D_r$ 仅表示逃到横向无穷的动量。记 $\mathfrak B_I$ 为普通局域列代数 $\mathfrak B$ 与角乘法在 $\mathcal K$ 中生成的代数。应用时只取可数个 $r$，无须在不可分的 $\mathcal L$ 上作不可数个逐点选择。

## 交换

有
$$
 \boxed{\quad
     e^{iuD_r}\in\mathfrak B_I',\qquad
      [D_r,P]=0,\qquad [D_r,H_{s,g}]=0,\qquad [D_r,D_s]=0 .
       \quad}                                                       \tag{2}
$$
交换均指强交换。前两项按[逃逸 (1)](tail.md)先在 $\mathcal L_I$ 应用再限制。轴上额外的常数伸缩可按有界角乘子保留。对最后两项，关键在于普通角空间中可以用固定角平均恢复作用。

具体地，先说明任何与 $\mathfrak B_I$ 及平移对易的有界酉 $C$ 都与原序列中的每枚 Schwartz 应力 $T(F)$ 的共同有界能带夹取对易。此处 $T(F)$ 不含角变量。先取实紧支时空测试，令 $S_j$ 是相应应力的闭包，由[应力从属性][energy]，
$$
      T_{j,N}=S_j\mathbf1_{|S_j|\le N}
$$
是同一菱形内的有界局域元。对任一固定能带，$T_{j,N}$ 与 $S_j$ 在其上相差范数至多 $C_L/N$，因为 $S_j^* S_j$ 在该带上有一致范数界，用[能量图 (1)][energy]两次即可。为属于 $\mathfrak B$ 的生成列，先在固定小时间窗卷积，此时截断误差同样成立。对未截断的应力，固定能带夹取下可按范数去掉时间磨光，误差在列中一致。能带投影与 $C$ 对易，应力紧带夹取的交换关系随之成立。一般 Schwartz 窗由图界和分片逼近。共同谱切口可先用连续紧带函数，避免在序列空间的能量原子处直接搬运指标函数。

对 $H_{s,g}$，两端先限共同物理能量带。横频先在离零紧片，法向平移作磨光，频率窗在共同带差集恒一。此法向轴可用 $\bar n_\theta$，因为只在带内取夹值。由[角频稿 (2)](angle.md)，对 $t$ 的每个固定光滑角平均，所得普通空间上的算子夹取由一枚 Schwartz 应力给出。因此其在 $\mathcal K$ 中的常值作用与 $C$ 对易，乘任意有界角权同样。对角段分格，在每格取平均值再乘该格指标；指标窗由固定光滑窗按一次范数逼近即可。在两个共同能带的夹取中，分格算子强趋于原来 $H_{s,g}$ 的夹取。确实只需对角常值输入和角阶梯输入检验，前者用普通空间中的向量值格平均收敛，后者先取适配网格。这里正是[角频稿末段](angle.md#在序列空间中的推论)的约化所保证的普通空间，而各平均算子在能带上有共同范数界。取 $C=e^{iuD_r}$ 即得所需交换。按横频一次范数去掉频率截断，再按能量紧性和 $b_s$ 带延拓，得 (2)。

## 角方向的凸性

对任何共同能带的 $w\in\mathcal K$，有
$$
        r\longmapsto \sqrt{\langle w,Q_r w\rangle}
                              \quad\text{为凸函数} .                 \tag{3}
$$
因 $b_r,Q_r,D_r$ 与平移、角乘法及其它 $Q_s$ 都强交换，(3) 在所有有理 $r$ 上也给联合谱点的标量凸性。即每个凸组合不等式几乎处处成立，先按联合谱片选取 $w$，若不等式在正谱片上严格反向，把三个值各限在足够窄区间，在该片选单位向量并作共同能带截断便矛盾。

证明 (3)。固定 $r$。在第 $r$ 轴取 $g_R(y)=y f_R(y)$，$F_R=H_{r,g_R}$。在 $b_r$ 上有界的带上，$e^{iz F_R}$ 由原网有界函数演算传下来，因[角频稿](angle.md)约化仍保持 $\mathcal K$。在原网用[饱和式][sat]，
$$
 \begin{aligned}
         b_{r+h}&=b_r-h k_r+h^2 a/2 ,\\
   e^{-iz F_R} k_r e^{iz F_R}&=k_r+z H_{r,g'_R},\\
   e^{-iz F_R} a e^{iz F_R}
               &= a+z\,i[a,F_R]+\tfrac12 z^2 H_{r,(g'_R)^2}.
 \end{aligned}                                                      \tag{4}
$$
此处后两式先在原网的半阶型域理解，$k_r$ 的横轴约定可由 $e(t+r)$ 相对任选的标准横轴改变一份 $b_r$，或将剖面横坐标随轴同时定向。型等式及多项式展开同[逃逸稿](tail.md#平移)。对固定有界能带的 $w$ 先取同一稍大有界能带的序列代表。令 $z_R$ 为 $i[a,F_R]$ 在该代表上的期望极限，由能带夹取也等于 $\mathcal K$ 中相应型配对。$\|g'_R\|_\infty$ 有公共上盖，故 $z_R$ 一致有界。

在 $\mathcal K$ 中，$b_{r+h}\ge D_{r+h}$，且后者与 $F_R$ 交换。对 $e^{iz F_R}w$ 使用此式。左边的 $b_{r+h}$ 期望至多是原网序列期望的极限，用正谱截断再取下半连续即可。因此由 (4)
$$
 0\le \langle w,Q_{r+h}w\rangle
       + z\left(-h\langle w,H_{r,g'_R}w\rangle+h^2 z_R/2\right)
       + z^2 h^2\langle w,H_{r,(g'_R)^2}w\rangle/4 .                 \tag{5}
$$
这里没有把可能损失的高能尾当等式传递。令 $R\to\infty$ 取 $z_R$ 的任意聚点 $Z_r$。因 $g'_R$ 一致有界且逐点趋一，两份荷均由[普通有限读数](diagonal.md)的谱测度强趋 $Q_r$。写 $q_r=\langle w,Q_r w\rangle$。取 (5) 的二次判别式给
$$
          q_r q_{r+h}\ \ge\ (q_r-h Z_r/2)^2,\qquad h\ne0 .
$$
若 $q_r>0$，对 $\sqrt{q_{r+h}}$ 给出过 $(r,\sqrt{q_r})$ 的全局支撑直线，若 $q_r=0$ 则零直线即可。这就证明 (3)。聚点只需固定 $r,w$ 后选一次，与 $h$ 无关。

[energy]: ../../20261211-ising-c4-08-even-spectrum/operator.md
[sat]: ../../20261211-ising-c4-02-entropy/review/local.md
