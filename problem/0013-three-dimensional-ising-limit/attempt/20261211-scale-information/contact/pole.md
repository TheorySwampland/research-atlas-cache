# 沿一枚核心角靠近首根时，二点的单极项和双极项

ising-max-04（t180），Lacia。候选。用[固定旧角 (1)–(2)](freeze.md)（13b670e6）、01 [双窗带标 (1)–(2)](../../20261211-c4-01-dilation-order/polar/marker.md)（d1ba848f）、[两点下盖](transit.md)所用的正系数。涉及同一对观察点的一次估计，未给多个点同时指定同一矩阵。

## 一次调剂

题定实际磁切线，$v=k+a$，非负有界紧支体窗，$F(v)=1$，$F(k),\lambda_2(v)\le1-d$，$d>0$ 固定。令 $x,z$ 为不同点，$0\le t<1$，记
$$
 \begin{aligned}
   P_{xz}(t)&=\frac{\Gamma_{xz}(k+t a)}{\Gamma_{xz}(k)},&
   s_{xz}^2&=\frac{\Gamma_{xa}(k)\Gamma_{za}(k)}{\Gamma_{xz}(k)},\\
   R_i(t)&=\frac{\Gamma_{ia}(k+t a)}{\Gamma_{ia}(k)},&
   r_i&=\frac{D_iF(v)}{D_a F(v)\Gamma_{ia}(k)}\qquad (i=x,z).
 \end{aligned}
$$
有 $0\le r_i\le1$。本页设 $0<s=s_{xz}\le C_0$，允许 $s\downarrow0$。记
$$
                P_{xz}(t)=1+s f_{xz}(t).
$$
在 $[0,1]$ 的固定复邻域中有
$$
 \boxed{\quad
     f_{xz}(t)=\frac{s r_x r_z}{(1-t)^2}
                        +\frac{L_{xz}}{1-t}+E_{xz}(t),
          \qquad |L_{xz}|+\sup|E_{xz}|\le C .
 \quad}                                                            \tag{1}
$$
$E_{xz}$ 全纯。邻域和常数只读 $d,C_0$。此外
$$
        R_i(t)=\frac{r_i}{(1-t)^2}+E_i(t),\qquad \sup |E_i|\le C   \tag{2}
$$
同样 $E_i$ 全纯。若 $r_x,r_z\ge c_0>0$，则
$$
              \boxed{\quad
           P_{xz}(t)\asymp_{d,C_0,c_0} 1+\frac{s^2}{(1-t)^2}.
              \quad}                                               \tag{3}
$$
所以在 $s$ 很小时，双极项虽有精确系数，仍需比较单极项。

## 表示与上盖

(2) 是固定旧角 (2) 的导数式。为得 (1)，在同一底表 $k$ 用两份标签 $a,z$，外标 $x$。可先把两点换成小体概率标。用固定旧角 (1) 的稳定多项式逼近，记
$$
       T=\begin{pmatrix}D&Q\\ Q^*&G\end{pmatrix},\qquad
                     b=(u,w).
$$
在 $t$ 保持实数时，第二标签的强度从零作一次微分，有
$$
       \Gamma_{xz}(k+t a)
                  =\|w+t Q^*(I-tD)^{-1}u\|^2 .                     \tag{4}
$$
这是在逼近表上的式子。$w,u$ 的平方范数分别为 $\Gamma_{xz}(k),\Gamma_{xa}(k)$，$\|Q\|_{\rm HS}^2=\Gamma_{za}(k)$，后者用 $\log\det$ 的两次混合导数。在非实参数的延拓中，平方用反射解析的左因子相乘，即把左侧行向量写成 $w^*+t u^*(I-t D)^{-1}Q$。

按固定旧角 (2) 的谱支撑证明，沿 $a$ 的第一倒根趋一，其余正倒根至多 $1-d/2$，负倒根绝对值至多 $1+o(1)$。可在沿 $a$ 的一元配分先由原双窗作 Schur 消元得此限，再用零点收敛，因为 (4) 的实现不必是消元使用的矩阵。固定数据时，首根单纯，充分晚有唯一第一特征值 $\lambda_*$。令 $P$ 为该一维投影。在 $[0,1]$ 的固定小复邻域内，扣去 $P/(1-\lambda_* t)$ 后的预解算子范数有共同上盖。故 (4) 的向量除以 $\sqrt{\Gamma_{xz}(k)}$ 后，为单位向量加上一份范数至多 $C s$ 的全纯项及
$$
               \frac{t\,Q^*P u}{(1-\lambda_* t)\sqrt{\Gamma_{xz}(k)}} .
$$
分子中去掉 $t$ 后的向量范数至多 $s$。所以展开平方、扣常数一并除以 $s$ 后，至多二阶极点，单极系数和全纯余项有共同上盖。固定窗时用正常族和第一极点周围小圆传极限。再由点标的固定数据收敛沿实 $0\le t<1$ 和同一正常族送点极限。双极系数由 $-\partial_x\partial_z\log M$ 在首根附近的展开直接给出
$$
       \lim_{t\uparrow1}(1-t)^2\Gamma_{xz}(k+t a)
                =\frac{D_x F(v)D_z F(v)}{D_a F(v)^2}.
$$
此处沿两个不同小体标微分后再缩到点，或先用两枚点的磁化分子和有界的双标分子即可。除以 $s\Gamma_{xz}(k)$ 得 (1) 的系数。

最后 (3) 的上盖由 (1) 直接得到。$s/(1-t)$ 大于充分大固定数时，双极项支配单极项和全纯项。范围内其余点用正系数 $P_{xz}(t)\ge1$ 得下盖。
