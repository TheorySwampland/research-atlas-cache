# 倍宽分歧项与正正 Casimir 压力的增益

## 1　严格界

用[转动矩 (1)、(5)–(7)](elmoment.md)、[倍宽比较 (1)](hwslab.md)及相应候选输入。沿用前稿的 $X[s],I,F,B,N,M_j,R,\mathcal H_\theta,C_\theta$，后稿的 $L_s=K_{2s}-K_s-J_{2s}$。简记 $p_s=\mathsf p(X[s])=s^2 I(s)$。以下为纸面候选。

任意题定真格的实际磁切线和 $0<a<b$ 都有
$$
  \boxed{\quad
    \int_a^b \left[p_s-\frac{\pi}{36}\overline K(X[s])\right]\frac{ds}{s}
                            \ \ge\ c\log(b/a)-C ,\qquad c>0 .
        \quad}                                                     \tag{1}
$$
在任意伸缩不变概率下，不但有相应严格平均界，而且对每个水平单位向量 $\theta$ 有等式
$$
 \boxed{\quad E p_1=\frac1{27}E C_\theta(X)
                            +\frac49 E[ R(1)+D_2(1) ],\quad
 D_j(s)=\int|\theta\cdot x|^j L_s(x)\,d^2x .\quad}                \tag{2}
$$
$R$ 是同壁两点的差与对壁点相对中点偏移的混合平方矩；$D_2$ 度量整膜反射奇响应超过正半膜响应的部分。两项各有统一正下盖。固定端上，若 $C_D$ 是旋转不变的单壁位移幅，则 $p_1>\pi C_D/36$。结合[固定端联合界 (1)](flfixed.md)得到，只用磁维数 $d$ 即有
$$
     p_1>\frac1{24\pi}\frac{(1-d/3)^{7/2}}{(1+d/3)^{5/2}} .
$$
此次增益越过[转动矩第 5 节](elmoment.md)所述标量凸测试的系数上限，因在两倍宽度同时使用了真实边界条件。

## 2　消去原先同壁损失的一部分

由[倍宽比较 (1)](hwslab.md)的近端双边估计，以及 $0\le L_s\le K_{2s}$ 的远端膜指数尾，对每个实数 $j>1$ 都有 $D_j(s)\asymp_j s^{j-4}$。此处只用了带权矩，未给 $L_s$ 在常数函数上取值。

先在宽度 $2s$ 用一次转动二阶矩，
$$
 \begin{aligned}
    N(s)&=N(2s)+M_2(2s)+D_2(s)\\
        &= I(2s)+2s F(2s)+D_2(s).
 \end{aligned}
$$
特别固定端上 $N(1)=3p_1/4+D_2(1)$ 且 $3N(1)>M_2(1)$。写 $\partial=d/d\log s$，则一般实际轨道上
$$
    s^2N(s)=\tfrac14(3p_{2s}-\partial p_{2s})+s^2D_2(s).
$$
把这个式子放入[转动矩 (7)](elmoment.md)，将多出的一项有限尺度差积分一次。定义
$$
       \widetilde{\mathcal H}_\theta(X[s])=
        \mathcal H_\theta(X[s])+\tfrac34 p_{2s}
                      -\tfrac94\int_1^2 p_{v s}\frac{dv}{v}.
$$
它仍有界连续。因末项中的积分导数为 $p_{2s}-p_s$，
$$
   \boxed{\quad
     \partial\widetilde{\mathcal H}_\theta(X[s])
       =\tfrac14 C_\theta(X[s])-\tfrac{27}4 p_s
                             +3[ sR(s)+s^2D_2(s)] .
           \quad}                                                  \tag{3}
$$
沿对数区间积分后对 $\theta$ 均匀平均，$C_\theta$ 平均为 $3\pi\overline K/4$，得 (1)。对不变概率积分则得 (2)。因此在取均值以前就知道原压力等式中哪一份正量可以精确兑成同轨道的压力项。

## 3　四阶的倍宽守恒

以 $Z(s)$ 表[转动矩第 3 节](elmoment.md)的有界截断四阶矩，暂改名以免同 $L_s$ 冲突，
$$
    Z(s)=\int (\theta\cdot x)^4
           [K_s(x)-\mathbf1_{\{|x|\le s\}}K_\infty(x)]\,d^2x .
$$
由直接相减及尺度律，
$$
   \boxed{\quad
     M_4(2s)+D_4(s)=Z(2s)-Z(s)
                      +\int_s^{2s} C_\theta(X[v])\frac{dv}v .
           \quad}                                                  \tag{4}
$$
特别 $E M_4(1)+E D_4(1)=(\log2) E C_\theta(X)$，故对壁四阶矩严格小于右侧且差额一致于不变概率。两个相邻的幂矩区间也有严格式。写 $M_j$ 表对壁绝对矩，$W_j^*$ 表 $K_\infty-K_s$ 的同权绝对矩，$K_j^*$ 表膜内 $K_s$ 的绝对矩。只在下式各自标出的收敛范围使用，均取宽一，
$$
 \begin{aligned}
     (2^{4-j}-1) E W_j^*
          &= E M_j+2^{4-j} E D_j,\qquad &&1<j<4,\\
     (1-2^{4-j}) E K_j^*
          &= E M_j+2^{4-j} E D_j,\qquad &&j>4.
 \end{aligned}
$$
直接对 $K_{2s}-K_s=J_{2s}+L_s$ 取矩，以 $s=1$ 及伸缩不变平均换掉左、右的宽二项即可。四阶边界 (4) 恰需留下截断圆环，不能当作两条式子的普通代入值。

(3) 仍有在固定端存留的两项正量。要控制非固定运动，需要把它们和同刻压力、位移的偏差比较，舍去任意一项就不能保持定点等号。这一推导未闭合 C。

