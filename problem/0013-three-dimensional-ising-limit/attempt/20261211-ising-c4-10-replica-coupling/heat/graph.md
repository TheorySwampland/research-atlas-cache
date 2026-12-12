# 前沿形状读数的质量一阶图估计

ising-max-10，Lacia。取[位置读数 (3)](read.md)和 08 [有号平移 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/charge/translate.md)（a83d99c9）的同一枚实际切线及全部候选输入。再用 02 [内部质量型 (1)–(2)](../../20261211-ising-c4-02-entropy/review/internal.md)及 03 [条件采样](../../20261211-ising-c4-03-even-channel/action.md#任意次条件采样)，分别为 117ab71c、ceebb9b6。$H=M^2,\ D=(1+H)^{1/2}$。

## 一份有速率的比较

设 $C>0$，$b$ 为实光滑窗，支在 $(-C,C)$。写
$$
   W_t=\mathcal B^*e^{-itm},\qquad
   L_t g=b(\Lambda-t) W_t\mathscr F^* g,
         \qquad g\in H^2(\mathbb R;\mathcal N_+),\quad
                             \operatorname{supp}g\subset[-C,C] .
$$
这里 $W_t\mathscr F^*g=\mathcal B^*\mathscr F^*g(\cdot-t)$ 中平移在 $\mathscr F^*$ 之前。给定单位形状空间上的实有界 Lipschitz 函数 $F$，以 $L$ 记其 Lipschitz 常数，置
$\nabla_F T=F(\nu)T-TF(\eta)$，$\nu,\eta$ 依读数稿。则对 $t>2C+1,\ n\ge0$，
$$
 \boxed{\quad
      \|D\nabla_F^n L_t g\|
          \le C_{n,C,b}\,(L/\sqrt t)^n
                     \|g\|^{1/2}\|g\|_{H^2}^{1/2}.
       \quad}                                                       \tag{1}
$$
$n=0$ 时因子取一。没有 $F$ 的绝对值代价，亦无自旋上限。

## 乘子能量

先说明对 $p$ 的有界 $W_2$-Lipschitz 函数 $A(p)$，常数为 $L_A$，及实 $x$，有
$$
 \begin{aligned}
  \|M b_t e^{xA(\mu)}v\|^2
      \le{}&\Re\langle b_t e^{xA(\mu)}v,b_t e^{xA(\mu)}Hv\rangle\\
            &+2\|b'_t e^{xA(\mu)}v\|^2+
                    2x^2L_A^2\|b_t e^{xA(\mu)}v\|^2 ,
 \end{aligned}                                                       \tag{2}
$$
$v\in\operatorname{Dom}H,\ b_t=b(\Lambda-t)$，撇表示窗的导数。另有
$$
       \|M e^{iy A(\mu)}v\|\le\|Mv\|+|y| L_A\|v\|
                     \qquad(v\in\operatorname{Dom}M).                \tag{3}
$$
证明用[位置上盖的采样](cost.md#有限采样)。将 $A$ 作用于居中经验概率，作为 $k$ 点函数的 Euclidean Lipschitz 常数至多 $L_A/\sqrt k$。平滑卷积，截在任意大盒，截断额外梯度可任意小。再于稍大盒上用光滑紧支张量连同一阶导数逼近。条件采样后得到实算子 $A_j$，有 $\Gamma(A_j)\le(L_A+o(1))^2$，且可取一致有界和强收敛到 $A(\mu)$。具体每个 $k$ 截断半径可取远大于 $k^2$，卷积、张量误差趋零，靠二阶矩和独立采样的强大数律逐谱点确认收敛。对这些逼近算子，乘子 $a=b_t e^{xA_j}$ 有
$\|M a v\|^2=\Re\langle av,aHv\rangle+\langle v,\Gamma(a)v\rangle$。乘积链式和二重对易子矩阵的正性给 (2) 的上盖，长度窗用内部抛物线的链式。相位按 02 (2)。强收敛和闭型下半连续性即得 (2)–(3)。同样论证用 $a=b_t A_j$ 给
$$
       \|M b_t A(\mu)v\|^2
        \le \Re\langle b_t A(\mu)v,b_t A(\mu)Hv\rangle
                         +2\|b'_t A(\mu)v\|^2+2L_A^2\|b_t v\|^2 .    \tag{4}
$$

## 在同一圆周上估计图

$L>0$，否则结论直接。减一常数使 $|F|\le2L$。在 $l(p)\ge t-C$ 上取
$A(p)=F((1/l(p))_*p)$。归一的 Lipschitz 常数至多 $2/(t-C)$，由分位数的 Hilbert 范数计算。按赋值加上常数乘距离取下确界，再截去超过原上下界的值，得全空间实延拓，$L_A\le4L/t$。

记 $z=x+iy$，$|z|=\sqrt t/L$，$v=W_t\mathscr F^*e^{-zF(\eta)}g$。于是 $Hv$ 是将 $g$ 换为 $-g''$ 的同一向量，因为 $H\mathcal B^*=\mathcal B^*m^2$。据读数稿 (3) 证明中的实指数估计，取门槛 $t-C,t+C$ 并作伴随，
$$
       \|b_t e^{xA(\mu)} v\|\le C_{C,b}\|g\| .
$$
$g$ 在支撑端点无原子。该式亦用于 $b'_t$，对 $Hv$ 改用 $\|g''\|$。代入 (2) 再用 (3)，得
$$
       \|D e^{zF(\nu)} L_t e^{-z F(\eta)}g\|
                       \le C_{C,b}\|g\|^{1/2}\|g\|_{H^2}^{1/2}.
$$
取全纯函数的 $n$ 阶导数即得 (1)。这里可先把 $D$ 作上端谱截断，用普通 Hilbert 值的 Cauchy 式后再去掉截断。

## 带形状的普通单向极限

取 08 有号平移稿的 $y_t,h,T_b$，两个输入 $v_\pm$ 在 $\operatorname{Dom} M$，同一 $b,F$，则
$$
 \boxed{\qquad
        \|D(F(\nu)b_t y_t-W_t F(\eta)T_b h)\|\longrightarrow0 .
         \qquad}                                                    \tag{5}
$$
先由 08 (2) 将 $b_t y_t$ 换成 $W_t T_b h$。为在左边乘 $F(\nu)$，先插入一枚稍大的光滑偏移窗 $\widetilde b_t$，在 $b_t$ 的支撑上为一。$\widetilde b_t F(\nu)$ 在质量一阶图上一致有界，直接用 (3) 于乘积的全局 Lipschitz 逼近或按上述链式，分两相位也可。具体取 $\alpha>2\|F\|_\infty+1$，该乘子除以充分大的常数后是 $\sin(\arcsin(\widetilde b_t F(\nu)/\alpha))$，可取 $0\le\widetilde b\le1$。对支在固定偏移窗的 $g=b\,\mathscr F h\in H^1$，(1) 在 $\widetilde b$ 上的 $n=1$ 式按 $H^1$ 稠密性给趋零的结论，因 $W_t\mathscr F^*$ 从 $H^1$ 到质量图一致有界。将 $F(\eta)$ 移到输入后，用 08 (2) 去掉 $\widetilde b_t$，左边的 $T_{\widetilde b}$ 对 $F(\eta)T_b h$ 为恒等。这给 (5)，无须先有整锥标准性。
