# 两端的 Blaschke 除法

沿用[迹槽复零点 (1)–(5)](trace.md)及所列候选条件。只用其中的 $F$、$Q=\sum_{n=0}^k Q_n s^n$ 和统一低质量段 $0<M<a$。可缩小 $a$ 使 $a<1/2$。与 06 端[剪切指数上盖](../../20261211-c4-06-exterior-response/light/exponential.md)的差别是零点先只对含减项的函数成立，需要在倒数动量上再作一次估计。

## 结论

令 $P_L=\mathbf1_{0<M<a,\ |S|\ge L}$。当 $L\ge k+3$ 时，
$$
 \boxed{\begin{aligned}
   \|P_L Q_n\|&\le C L^{-n-3/2} &&(0\le n\le k),\\
   \|P_LF(s)\|&\le C L^{-1/2} e^{-c Ls}+C L^{-3/2}
                                    &&(0\le s\le1).
 \end{aligned}}                                                       \tag{1}
$$
特别 $P_L N_1$ 有 $O(L^{-1/2})$ 上盖，$0<s\le1$ 固定时 $P_L\nu(1) Z^{\rm tr}_s$ 有 $O_s(L^{-3/2})$ 上盖。常数用全轨道积分的范数，不含 $m$ 总质量因子。

## 倒数参数

记 $Y=PF+Q$，$P$ 同[迹槽稿 (2)](trace.md)，$\epsilon=L^{-1}$，以下先取 $L$ 充分大。$Y(1/z)$ 在
$$
               z_j=(1-i\operatorname{sgn}(j)M)^{-1}
$$
有至少 $|j|-2$ 阶逐谱点零点，$\Re z_j\ge 4/5$，$|z_j|\le1$。在 $\Re z=\epsilon$，由[迹槽稿 (3)](trace.md)，
$$
      \|F(1/z)\|\le C \epsilon^{3/2}(1+|z|/\epsilon)^4 .
$$
令 $b_j(z)=(z-z_j)/(z+\bar z_j-2\epsilon)$，其在该直线上模为一。设
$$
            T_L=\sum_{n=0}^k L^n\|P_LQ_n\| .
$$
在 $\Re z\ge\epsilon$ 以谱乘法除去 $b_j(z)^{|j|-2}$，并乘 $(1+z/\epsilon)^{-m}$，其中 $m>k+5$ 固定。所得
$$
             (1+z/\epsilon)^{-m}
                   b_j(z)^{2-|j|}\big(P_LY(1/z)\big)_j
$$
拼成的向量范数至多 $C(\epsilon^{3/2}+T_L)$。边界上直接用前式及 $|z|\ge\epsilon$。内点先截到有限自旋，零点可除性由逐谱点一致局部 Taylor 上盖及紧的零点范围得到，详见 [06 的可除性](../../20261211-c4-06-exterior-response/light/zero.md#移动零点)。在无穷远用上面的同一增长估计，因 $\Re(1/z)\ge\epsilon/|z|^2$，截后各逆因子一致趋一。对单位向量配对用大半圆最大模原理，再解除自旋截断。这个论证不需无限自旋上的无界逆乘子事先存在。

取 $z=t/L$，$2\le t\le L$。因
$$
  1-|b_j(z)|^2=
       \frac{4(\Re z-\epsilon)(\Re z_j-\epsilon)}
                          {|z+\bar z_j-2\epsilon|^2},
$$
$|b_j(t/L)|^{|j|-2}\le e^{-ct}$。因此
$$
     \|P_L Q(L/t)\|
           \le C(t/L)^{3/2}
              + C(1+t)^m e^{-ct}(L^{-3/2}+T_L).                    \tag{2}
$$
对 $t=B,2B,\ldots,(k+1)B$ 用 (2)，$B$ 是要选的大常数。以 $1,1/2,\ldots,1/(k+1)$ 为插值节点，先恢复 $P_LQ_n(L/B)^n$，再逐项乘 $B^n$。由固定矩阵的有界性，
$$
         T_L\le C_{B,k}L^{-3/2}
                      + C_k(1+B)^{m+k} e^{-cB} T_L .
$$
令 $B$ 充分大吸收末项，随后 $L\ge(k+1)B$ 即得 (1) 首行。较小的 $L$ 用系数本身的有限范数。

## 原参数

现在对 $Y(z)$ 用同一除法，零点换为 $1-i\operatorname{sgn}(j)M$。记 $d_L=\|P_L Y(0)\|$，由[迹槽稿可积波](trace.md#可积波)，
$$
    \|F(z)-F(0)\|\le C |z|/\sqrt\epsilon
                                \qquad(\Re z\ge\epsilon).
$$
在边界 $\Re z=\epsilon$ 上，多项式差 $Q(z)-Q(0)$ 乘同一衰减因子后范数至多 $C\epsilon$。用上述最大模论证得对 $2/L\le s\le1$，
$$
   \|P_L Y(s)\|\le C(1+Ls)^m e^{-cLs}(d_L+L^{-1/2}).
$$
取 $s=B'/L$，$B'$ 为充分大的固定数。用 $\|Y(s)-Y(0)\|\le C\sqrt s$ 并吸收 $d_L$ 项，即得 $d_L\le C L^{-1/2}$。回代、略减 $c$ 以吸收多项式，$0\le s<2/L$ 时仍用实轴增量。最后减去 (1) 首行所控的 $P_L Q(s)$，得到次行。

**核验边界**　这里没有断言固定 $s>0$ 时 $P_L F(s)$ 本身有指数尾，额外的 $L^{-3/2}$ 来自常数减项。结论仅需低质量段上的移动零点和迹波的两端幂界。
