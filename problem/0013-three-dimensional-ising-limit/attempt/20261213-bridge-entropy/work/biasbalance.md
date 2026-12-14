# 有号响应的逐行守恒与严格补偿

## 1　两条零和公式

用[偏置能量 (1)–(5)](biasenergy.md)、[远端恢复 (1)](biasrecover.md)的候选输入。$K_h$ 表在局部实底场 $h$ 下把截断二点对整个均匀偏置轴积分。记
$$
     A_X(h)=K_h-K_0,\qquad
     B_X(h)=\int_0^1 A_X(sh)\,ds .
$$
这里场 $h$ 有界、紧支、实 Lipschitz。尽管真空核 $K_0$ 在对角不可积，$A$ 与 $B$ 都满足
$$
 \boxed{\quad \int_{\mathbb R^3} A_X(h;x,y)\,dy=0
         =\int_{\mathbb R^3} B_X(h;x,y)\,dy
                      \quad\text{对几乎每个 }x .\quad}             \tag{1}
$$
两积分都绝对收敛，亦可对 $x$ 再作任意有界紧支涂抹。精确的非线性余项为
$$
 D\mathcal I_X(h)k-D^2\mathcal I_X(0)[h,k]
                   =-\iint k(x) B_X(h;x,y) h(y)\,dx\,dy .         \tag{2}
$$

在有限图上，(1) 对任意磁单位换算都逐行成立，因为每一行对偏置积分的和与 $h$ 无关。对连续场，不能分别对两项积分。令 $a=\|h\|_\infty$。有
$$
       \int_{\mathbb R}|C_{t+h}(x,y)-C_t(x,y)|dt\le C a G(x-y).
                                                                    \tag{3}
$$
事实上 $|t|\le a$ 用撤场二点。$t>a$ 时，GHS 逐点给 $C_{t+a}\le C_{t+h},C_t\le C_{t-a}$，亦即两者都在这两个端点之间。积分后只剩长度 $2a$ 的初段上界，负侧同理。于是近对角可积且无接触质量。$x$ 局限于紧集、$y$ 很远时，用[偏置能量 (5)](biasenergy.md)及大场界得到对 $x$ 窗平均、每单位 $dy$ 至多 $C_{h}g(|y|)/|y|^3$ 的尾，亦可先在 $y$ 端按单位盒求积。该估计可统一于 $sh,0\le s\le1$。

现在只对 $[-T,T]$ 求 $y$ 行和再作差，按偏置能量稿第 2 节得
$[m_{t+h}(x)-m(t)]_{-T}^T$，以局部窗理解。该式由均匀场夹逼趋零，(3) 及远尾界允许换序并去掉截断。得 (1)。将偏置能量稿 Hessian 公式沿 $sh$ 积分，展开四项，用对称性与 (1) 得 (2)。

## 2　补偿在每个非零正窗上都是真实的

取光滑紧支非负概率窗 $w$、$h=\lambda w$，$\lambda>0$。定义有号可积函数
$$
         d_{X,\lambda}(y)=\int w(x)B_X(\lambda w;x,y)\,dx .
$$
记 $w_D=w(\cdot-De)$，$e$ 为任意单位向量，$b_D=K_0[w,w_D]$。有
$$
 \boxed{\quad
   \frac{\int d_{X,\lambda}(y)w_D(y)dy}{b_D}
        = \frac{l_X(\lambda w)}{\lambda}-1+O(D^{-\xi}),
       \qquad \frac{l_X(\lambda w)}{\lambda}<1 .
      \quad}                                                       \tag{4}
$$
误差对方向一致。确实 (2) 取 $k=w_D$，由[远端恢复 (1)](biasrecover.md)得等式。严格号用[奇荷第 3 节](criticalform.md)的正测度表示
$$
       l_X(\lambda w)/\lambda=\int (1+\lambda^2 s)^{-1}d\nu_w(s).
$$
$\nu_w$ 是概率，不能集中于零，因 $l_X$ 沿整条实射线有界。故 (4) 的损失随剂量严格增加至一。

特别地，非负窗上的远端亏损须由**有限距离的严格正增量**支付。更精确，令 $\widetilde d(z)=\int d(y)w(y-z)dy$，则对充分大的 $R$，
$$
         \int_{|z|<R}\widetilde d(z)\,dz
               =-\int_{|z|\ge R}\widetilde d(z)\,dz
               \asymp_{X,w,\lambda} g(R)>0 .                      \tag{5}
$$
因为 $b_D\asymp g(D)D^{-3}$，滑动幂给球外积分可比于 $g(R)$。(5) 同时给出符号及精确衰减量级。因此即使原底场 $h$ 全正，对整个偏置轴平均后也不能逐距离沿用正偏置的 GHS 号。

## 3　什么样的单侧估计足够

这里给一个可用于比较两份真空的结论，指出 (1) 的力度。若 $X,Y$ 以相同磁单位给出，对每个非负光滑紧支 $h$，几乎每行
$$
                  B_X(h;x,\cdot)-B_Y(h;x,\cdot)
$$
各自不变号，则 $X=Y$。允许符号取决于 $x,h$ 和两份真空。也可只对每条正射线的原点附近成立。以 $A$ 代 $B$ 也足够。

确实 (1) 先逐行给等号。取 $h=\lambda w$，(2) 沿射线积分，若只在原点附近有此式，则用[偏置能量第 3 节](biasenergy.md)的实解析延拓。故 $\mathcal I_X(\lambda w)-\mathcal I_Y(\lambda w)$ 为纯二次项。两边除以 $\lambda^2$ 后分别趋零，由偏置能量稿 (2) 末行及支配收敛，支配函数为 $C g(r)r^{-3}|\delta w|^2$。于是能量相同。用 $w+\epsilon v$ 的非负窗测量并在 $\epsilon=0$ 求导也有相同的一阶响应与真空二阶混合响应。[远端恢复 (1)](biasrecover.md)给整个磁律相同。

这说明比较两份偏置响应时无需预先证明两份真空二点谱相同。也说明直接尝试用逐点 GHS 把交错的响应全部压成一个符号为何困难。若两理论不同，存在同一局部底场和正测度的锚点集合，每个锚点都必有精确平衡的正负两部分。本文没有证明真实尺度变化使这种转移消失。
