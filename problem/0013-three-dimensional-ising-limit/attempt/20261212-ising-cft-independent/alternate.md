# 两种温度剖面快速交替时的型域

承接[温度演化 (1)、(5)](evolution.md)，只用该文的实际临界磁列与候选输入。对实有界紧支空间剖面 $a,b$，记
$$
      \mathcal Q_b=\operatorname{Dom}(H_b+C_b)^{1/2},
                    \qquad H_b+C_b\ge1,
      \quad [b]^2=2\int_0^1(1-h)W_{bb}(h)\,dh.
$$
第一项不依赖选择哪个充分大的实平移。第二项可为无穷。令 $c=(a+b)/2$。对 $T>0$，有强极限
$$
 \boxed{\quad
     \lim_{n\to\infty}
       \left[
           K_a(T/4n)\,K_b(T/2n)\,K_a(T/4n)
        \right]^n
             =e^{-T[a-b]^2/8}K_c(T),
      \qquad K_b(t)=e^{-tH_b}.
        \quad}
 \tag{1}
$$
指数为负无穷时，右边定义为零。若
$$
             \int_{0<|z|\le1} K_X(z)\,d^3z=\infty ,
$$
则对任何 $a,b$ 不几乎处处相同，
$$
 \boxed{\qquad \mathcal Q_a\cap\mathcal Q_b=\{0\} .\qquad}
 \tag{2}
$$
因此即使各个演化都在原磁空间上，体方差的奇异性仍能改变整个能量型域。这里判别的是**连续去心热核**，与仅存在于格点接触项的方差区分。

## 连续热核的平面判别

记 $A(s)=\sqrt{K_X(s e_1)}$ 如[磁平方 (2)](square.md)。对任意非零实 $b$，小 $h>0$ 时
$$
                      W_{bb}(h)\asymp_b h^2 A(h)^2 .
 \tag{3}
$$
确实 $\int b(x)b(x+y)\,d^2x$ 连续，原点为 $\|b\|_2^2$，在某邻域有正下界。$K_X$ 为正，限制于 $|y|\le h$ 给相应下盖。邻域之外的负贡献有界，且 $h^2 A(h)^2\to\infty$，由[热幂 (2)、(5)](input.md)中 $2\alpha+\gamma>1$。在 $h\le|y|\le1$ 按二幂分壳，用 $A(s)/A(h)\le C(h/s)^{2\alpha+\gamma}$，得到同阶上盖。故 $[b]^2$ 有限恰在连续去心热核可积的一支。

## 计算交替的标量

令 $b_n(v)$ 为 (1) 左侧的分段表，$0<v<T$。它弱趋于常值 $c$。由[多段 (5)](evolution.md)，磁矩阵元中 $\mathcal D$ 的部分趋于相应 $c$ 的值。计算[线性扣除 (6)](duration.md)的 $Q[b_n]$。第一行有统一上盖。若 $[a-b]^2=\infty$，对任意 $\epsilon>0$ 先在 $w-v>\epsilon$ 上计算第二行的积分。混合段的指示在两变量上弱趋于 $1/2$，因为两变量分开的张量测试可各自取弱极限，其线性组合在 $L^1$ 中稠密。故该项的绝对值下极限至少为
$$
               \frac12\int_\epsilon^T (T-h)W_{a-b,a-b}(h)\,dh .
$$
由 $W\ge0$ 未计部分同号。送 $\epsilon\downarrow0$ 得 $Q[b_n]\to-\infty$。

若连续去心热核可积，(5) 直接写成
$$
     Q[b_n]=\int_0^T\int_0^T W_{b_n(v)b_n(w)}(|v-w|)\,dv\,dw
                         -\int_0^T[b_n(v)]^2\,dv .
$$
第一项在极限中以 $c$ 代两端。第二项是 $T([a]^2+[b]^2)/2$。因此 $Q[b_n]\to q_c(T)-T[a-b]^2/4$。当 $a=b$ 时用半群性，不必作可积性假设。

由共同算子范数上盖，以上磁矩阵元收敛给出弱算子收敛。左侧的平方正是总时长 $2T$、段数指标 $2n$ 的同一算式，极限是 (1) 右侧的平方，故收敛为强算子收敛。

## 型域矛盾

将两个生成元各自加上充分大常数，使相应 $A(t),B(t)$ 成正收缩半群。零极限不变。若存在共同型域的单位向量 $\psi$，令 $S_n=A(T/4n) B(T/2n) A(T/4n)$。有
$$
             \langle\psi,(1-S_n)\psi\rangle\le C_{\psi,T}/n .
$$
第一部分 $1-A(T/4n)^2$ 直接用谱定理。第二部分是 $\|(1-B)^{1/2} A\psi\|^2$，把 $A\psi$ 拆为 $\psi+(A-1)\psi$。前者用 $B$ 的型域，后者用 $(1-A)^2\le1-A$。因 $S_n$ 正收缩，Jensen 给 $\langle\psi,S_n^n\psi\rangle\ge(1-C_{\psi,T}/n)^n$，极限下界正。与 (1) 的零极限矛盾，即证 (2)。
