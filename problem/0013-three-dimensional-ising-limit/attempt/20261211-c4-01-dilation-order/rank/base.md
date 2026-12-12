# 以首根前的中间剂量作基点

ising-01 · Lacia。候选。接[实水平正谱 (1)–(3)](pencil.md)、05 [正支 (1)–(5)][positive]。这一步同时缩小跨根区间、放宽正水平并在原质量极小时保留外探针的下盖。采用[内根 (4)–(6)](inside.md)的原格或实际切线及相应前提。

## 在任意基点相减

沿用[实水平稿](pencil.md)的 $s=z^2,L,Q,R,P_c$。取无穷远磁标、$F(v)<1$，写
$$
    T=L(1),\quad U=P_0(1),\qquad
    0\le y<1,\qquad p'=L(y),\quad B=Q(y),\quad U_y=P_0(y).
$$
$p'<T$。对任意 $c<p'$，$P_c$ 在 $[y,1]$ 上无极点。令 $s_1=F(v)^{-2}$，$\Lambda_c=\{\lambda>s_1:L(\lambda)=c\}$，记
$$
   W_\lambda=\frac{1-y}{(\lambda-1)(\lambda-y)L'(\lambda)},\qquad
   D=U_y+(B-U_y)\frac{c^2}{(p'-c)^2}.
$$
对任意 $d>0$ 有
$$
 \boxed{\begin{aligned}
   \sum_{\lambda\in\Lambda_c} W_\lambda
      &\le \frac{T-p'}{(p'-c)(T-c)},\\
   \sum_{\substack{\lambda\in\Lambda_c\\ \lambda-1\le d(1-y)}}
            W_\lambda R(\lambda)
      &\ge P_c(1)-P_c(y)-(1+d^{-1}) D .
 \end{aligned}}                                                     \tag{1}
$$

首式对 $-1/(L-c)$ 在 $1,y$ 两点取差。它是 Pick 函数，例外极点若存在则在 $y$ 左方，线性项及全部极点均给非负差。次式对 $P_c$ 取差，保留指定极点。这两份谱纯离散，因为函数都亚纯。对 $P_c$ 的一个极点 $\lambda$，两点差对 $(1-y)P'_c(y)$ 中同一极点的比值为 $(\lambda-y)/(\lambda-1)$。左方至多一，右方去掉近层后至多 $1+1/d$，任何线性项亦然。由[矩阵正谱 (1)](pencil.md)的矩阵 $\mathcal M$，
$$
    (1-y)\mathcal M'(y)\preceq \mathcal M(y).
$$
因为每个谱点 $t$ 都在 $[0,1)$，$(1-y)t\le1-yt$。取向量 $(-B_{\rm off}(y)/(p'-c),1)$，$B_{\rm off}$ 为右上角，得到 $(1-y)P'_c(y)\le D$，正如 [05 原点计算 (2)][positive]。这给 (1)，不需在零基点估外窗的总质量。

## 同时读全部水平

取 $-\infty<c\le p'/4$，则 $D\le B$、$P_c(y)\le B$，且
$$
      P_c(1)\ge
        \begin{cases}
         U,&c\le0,\\
         (1-2c/p')U-(2c/p') B,&0<c\le p'/4 .
        \end{cases}                                                \tag{2}
$$
后者由 $P_{p'/2}(1)\ge P_{p'/2}(y)=2U_y-B$，及 $P_c(1)$ 关于 $c<T$ 凹。若 $B/U\to0$，取 $\omega\to\infty$ 使 $\omega B/U\to0$。在每行对上述**每个实水平**都存在 $\lambda$ 使
$$
 \boxed{\begin{gathered}
     L(\lambda)=c,\qquad 0<\lambda-1\le
              (1-y)\,\omega B/U,\\
     D_f J(\sqrt\lambda v)-m\ge
        \left(1-\frac{2\max(c,0)}{p'}-o(1)\right)
                 \frac{(p'-c)(T-c)}{T-p'}\,U .
 \end{gathered}}                                                   \tag{3}
$$
这里 $m=|f|$，误差对所有 $c$ 一致。用 (1)–(2)，置 $d=\omega B/U$，在保留的有限层上取 $R(\lambda)$ 最大值，最后用 $\lambda>1$。负水平也可另用[负支 (6)](level.md#盒列的应用)保留 $q_f(v)$。式 (3) 的宽度统一，未声称 $\lambda$ 能按 $c$ 连续选取。

## 原内窗总质量可以很小

取[无源盒列 (4)–(5)](inside.md)的整份假设和所选外探针 $f$，沿用 $g_R,m,A$。由 05 [内根剩余量 (1)][collar]，
$$
         U\gtrsim\sqrt{mA},\qquad T g_R\gtrsim1,\qquad
                     g_R^2m\lesssim1,\qquad A\gtrsim N^{\eta_1}.
$$
取充分小的固定 $\epsilon>0$。若 $p=|v|<\epsilon/g_R$，取唯一 $y\in(0,1)$ 满足 $L(y)=\epsilon/g_R$。否则取 $y=0$。两种情形都有
$$
     p'\asymp1/g_R,\qquad B\lesssim g_R m .
$$
第二种由 $p\lesssim1/g_R$ 及支撑分隔直接得。第一种因 $g_R J(\sqrt y\,v)=\epsilon\sqrt y$，每枚外站有固定倍 $R$ 的无源盒，05 [无源点 (1)][point]给 $q_f(\sqrt y\,v)\lesssim g_R^2 m J(\sqrt y\,v)$，再除以 $\sqrt y$。外标与内支撑均为有界体窗时同样逐站传递。

所以有模型常数 $c_0>0$，对所有 $c\le c_0/g_R$，同一个内窗和探针可在相应的某个 $\lambda$ 同时读到
$$
 \boxed{\begin{gathered}
      J(\sqrt\lambda v)=c\sqrt\lambda,\qquad
      0<\lambda-1\lesssim (1-y)\,\omega g_R\sqrt{m/A},\\
      \frac{D_f J(\sqrt\lambda v)}m
           \gtrsim \frac{\sqrt A}{g_R\sqrt m}
           \gtrsim N^{\eta_1/2}.
 \end{gathered}}                                                   \tag{4}
$$
$\omega$ 可任取趋于无穷且 $\omega g_R\sqrt{m/A}\to0$ 的数。特别是 $c=0$ 时，**同一层的真实磁分子根**也必须有这份强制响应。其下盖不因 $g_R|v|\to0$ 而退化。若还要利用短对优势，(1) 可保留 $D$，不必一概换 $B$。这里仍在跨根一侧，清洁点上盖只用于 $y$，没有用在越根的 $\lambda$。

[positive]: ../../20261211-ising-c4-05/zero/positive.md
[collar]: ../../20261211-ising-c4-05/zero/collar.md
[point]: ../../20261211-ising-c4-05/zero/point.md
