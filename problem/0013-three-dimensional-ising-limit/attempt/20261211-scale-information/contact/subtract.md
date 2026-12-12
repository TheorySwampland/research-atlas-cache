# 只数宿主以内的尺度，首根过渡到留数

Lacia，ising-max-04（t180）。候选。沿用[高荷球计数 (1)–(5)](length.md)、[高荷长段 (1)–(4)](stretch.md)及[内盒选择 (1)–(2)](island.md)。本页只在最后一条真实光谱上取首根极限。若直接将计数稿 (1) 两边减去任意大的共同发散项，其相对误差并不足用。

## 截到任一宿主

设题定实际磁切线的非负有界体窗 $v$ 支于边长 $H$ 的立方，$F(v)\le1$。用计数稿的 $g,G_0,P_B$，写
$$
     \mathcal H_B^H(v)=\int_0^H P_B(v,r)\,d\ell(r),\qquad
                  d\ell=-d\log G_0 .
$$
局部首根取 $J=+\infty$。$B$ 固定足够大。对 $0<b<1$ 定义
$$
     \mathcal R_b^H(v)=
     \begin{cases}
       L_b(v)-\log(1+g_H J(v)), & F(v)<1,\\[2mm]
       \displaystyle\log\frac{1}{g_H p(v)}
          + \sum_{j\ge2:\ \lambda_j(v)\ge b}
                      \log\frac1{1-\lambda_j(v)}, & F(v)=1,
     \end{cases}
$$
其中 $p(v)=\lim_{t\uparrow1}(1-t)J(t v)>0$。则对任意 $0<\eta<1/2$，有 $c,C>0$ 使
$$
   \boxed{\quad
         \left|\,\mathcal R_b^H(v)-\mathcal H_B^H(v)\right|
                      \le\eta\mathcal H_B^H(v)+C N_c(v)+C F(v).
   \quad}                                                         \tag{1}
$$
其中 $L_b$ 为全部超过或等于 $b$ 的正倒根的对数亏量和，$N_c$ 为倒根至少 $c$ 的枚数。常数读取 $B,b,\eta$、共同二点根比较常数及模型。$F(v)>b/2$ 时最后一项直接并入计数。

## 只在尚未超过宿主磁单位时支付相对误差

先取 $F(v)<1$。记 $P(u)=\log(1+g_H J(u))$，对整树一律用同一宿主边长。$r\ge H$ 时由两荷乘积至多一枚球计入，且整张表可以放进一球。因此
$$
                  \mathcal H_B(u)-\mathcal H_B^H(u)=P(u)+O_B(1).
                                                                    \tag{2}
$$
一次切分仍用计数稿的 $a=b/2$，记
$$
 \begin{aligned}
   D^H&=\mathcal H_B^H(v)-\mathcal H_B^H(h)-\mathcal H_B^H(k),\\
   E&=\log\frac{1+g_R j(t_0)}{1+g_R J(h)},\qquad
   Y=\log\frac{j(t_*)}{j(t_0)},\qquad
   P_0=\log(1+g_H j(t_0)).
 \end{aligned}
$$
$R\le C H$，由最小外表半径定义，且 $x$ 到全部支撑距离至多 $C H$。由高荷长段 (1) 的 $k_t$ 上盖，在半径 $\max(t_0,C H)$ 处得 $P(k)\le C$。用 (2) 及计数稿 (3) 得
$$
       D^H=E-[P_0-P(h)]+Y-[P(v)-P_0]+O(1).                        \tag{3}
$$
第一对差至少 $-C$，因为 $g_H\le C g_R$，$j(t_0)\ge J(h)$。又
$$
         P(v)=\log(1+g_H j(t_*))+O_A(1).
$$
当 $t_*$ 包含全支撑时相等。否则 $t_*\le C H$，在 $\max(t_*,C H)$ 处用高荷长段的事后上盖即可。故
$$
    \int_{j(t_0)}^{j(t_*)}\mathbf1_{\{g_H u\le1\}}\frac{du}{u}
                        \le Y-[P(v)-P_0]+O_A(1)
                        \le D^H+O_A(1).                            \tag{4}
$$
第一步也可把指示函数换为 $1/(1+g_H u)$，两积分差绝对值至多 $2\log2$。

高荷长段 (4) 给的相对误差在积分时不超过
$$
        \int_{t_0}^{t_*} \min\{\eta,C T(t)^{-1/3}\}\,d\log j(t).
$$
在 $g_H j(t)\le1$ 的部分用 (4)。在其余部分，凡仍有磁荷新增的半径均不超过 $C H$，所以 $T(t)\ge c g_H j(t)$，这段积分至多 $C\int_1^\infty u^{-1/3}du/u$。因此计数稿 (4) 可以改成
$$
         \left|-\log S_\infty-[P(v)-P(h)-P(k)]-D^H\right|
                            \le\eta D^H+C_\eta .
$$
沿树相加，结合计数稿 (5)，当叶上 $F\le a$ 时 $P$ 至多 $C_a F$，因支撑仍在 $H$ 内。若顶盒即为叶，保留这个上盖，否则所有叶的总费用至多 $C N_c$。这证明了根前 (1)。

## 根上

沿 $t\uparrow1$ 对 $tv$ 使用根前式。首根单纯且有正远标，故首项 $\log(1/(1-t))$ 减去 $P(tv)$ 趋于 $\log(1/(g_H p(v)))$。恰好等于 $b$ 的次排名可另付 $C_b N_c$。严格高荷门槛下 $P_B(tv,r)$ 单调趋 $P_B(v,r)$，达到根的局部盒用磁荷发散处理，任意有限可行球族可逐一取极限。故 (1) 仍成立。这一步没有把第二排名的亏量当作固定常数。
