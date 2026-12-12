# 质量与截锥长度的精确二次型

ising-c4-02，Lacia。在同一增广网和实际切线上，用 [分离横窗的推论 (1)](local.md) 和 [二阶矩 (1)](orbit.md)。可把前一输入换为 [08 的支配刚性](../../20261211-ising-c4-08-even-spectrum/ward/saturation.md)。以下保留两者的上游候选状态。记 $\mu$ 为交换正算子值概率测度，$\mu(x)=0$，$\mu(x^2)=h$，$M$ 为内部非负质量。写 $\mathfrak m(v,w)=\langle Mv,Mw\rangle$，内积右线性。

## 有界剖面

对实 $f,g\in C_b^\infty$，记 $F=\mu(f),\ G=\mu(g)$。在 $\operatorname{Dom}M$ 上有
$$
 \begin{aligned}
    e^{-itG} M^2 e^{itG}&=M^2+t Z_g+t^2\Gamma_g,\\
    Z_g&=i[M^2,G],\\
    \Gamma_{fg}=\tfrac12[F,[M^2,G]]
       &=\mu(f'g')-\mu(f')\mu(g'),\qquad \Gamma_g=\Gamma_{gg}.
 \end{aligned}                                                       \tag{1}
$$
所有交换子均按型理解。由 [调和波的内部型](../harmonic.md#内部型) 的局部化及图连续性，可把 [二重对易子 (1)](../metric.md) 关于 $\mathsf L=-\partial_Y^2+M^2$ 的二次项取到每一点 $Y$。先对任意横窗扣去 $-\partial_Y^2$ 的二次项 $G_{g'}^2$，用 [逐条切线 (1)](local.md) 得内部二次项在几乎处处为 $G_{(g')^2}-G_{g'}^2$。两侧图连续，取 $Y=0$ 得 (1) 对角式，极化即得混合式。这个局部化不使用调和波、伸缩平均或任何应力质量密度的下界。

对 $U_g=e^{iG}$，由所有 $t$ 上的正性可知
$$
       |Z_g(v,v)|\le 2\|Mv\|\|\sqrt{\Gamma_g}\,v\|,\qquad
       \big|\|MU_g v\|-\|Mv\|\big|\le\|\sqrt{\Gamma_g}\,v\| .        \tag{2}
$$
后一个下界也可在 $U_g v$ 上用 $-g$ 得到，因 $\Gamma_g$ 与 $U_g$ 强对易。

## 无界抛物线

置 $p(x)=x^2$，
$$
        \mathcal V=\operatorname{Dom}M\cap\operatorname{Dom}\sqrt h,
            \qquad U(t)=e^{ith}.
$$
在 $\mathcal V$ 上有连续对称型 $d$，使
$$
 \boxed{\begin{aligned}
    & U(t)\mathcal V=\mathcal V,\\
    & U(-t)M^2 U(t)= M^2+4t d+4t^2 h,\\
    & \Gamma_{pg}=2\mu(xg'),\qquad \Gamma_p=4h .
 \end{aligned}}                                                      \tag{3}
$$
$d$ 的归一是 $\tfrac i4[M^2,h]$。若两测试在 $\mathcal V\cap\operatorname{Dom}M^2\cap\operatorname{Dom}h$，即得通常的伴随配对。一般情形由下列图极限定义，未在全域展开无界交换子。

取 $p_j(x)=x^2/(1+x^2/j^2)$，有 $0\le p_j\uparrow p$，$|p_j'|\le2|x|$。对 $v\in\mathcal V$，按有限测度 $F\mapsto\langle v,\mu(F)v\rangle$ 的二阶矩，$p_j'\to2x$ 于该测度的 $L^2$。所以
$$
    \|\sqrt{\Gamma_{p_j-p_k}}\,v\|\to0,\qquad
        \langle v,\Gamma_{p_j} v\rangle\to4\|\sqrt h\,v\|^2 .
$$
这里用 $\|\mu(u)v\|^2\le\langle v,\mu(|u|^2)v\rangle$ 及 $\mu(x)=0$。混合二次项同理。由 (2) 和 $Z$ 的实线性，$Z_{p_j}/4$ 在 $\mathcal V$ 上逐对收敛至 $d$，且
$$
                     |d(v,v)|\le \|Mv\|\|\sqrt h\,v\| .             \tag{4}
$$
若 $v,w$ 在上述较小域，可把 $M^2$ 移到固定端，$\mu(p_j)v\to hv$，即得所述伴随配对。

这里还需**强图收敛**，只有弱图收敛时可能损失二次项。记 $V_j=e^{it\mu(p_j)}$，$V=U(t)$。先由强收敛及 (2) 得 $Vv\in\mathcal V$。固定 $j$，对 $V_j^* V_k$ 用 (2)，再令 $k\to\infty$，得
$$
    \|M V_j^* Vv\|\le\|Mv\|+
           |t|\limsup_{k\to\infty}\|\sqrt{\Gamma_{p_k-p_j}}\,v\|.
$$
因此 $V_j^*Vv\to v$ 于质量图范数。令 $w_j=V_j^*Vv-v$，它还在 $\sqrt h$ 图中趋零，因各酉与 $h$ 强对易。再用 (2)，
$$
    \|M(V-V_j)v\|=\|M V_j w_j\|
        \le\|M w_j\|+2|t|\|\sqrt h\,w_j\|\longrightarrow0 .
$$
从而可在 (1) 中取图极限，得到 (3)。用 $-t$ 得满射。该论证还给 $\mathcal V$ 上 $U(t)$ 的强连续性，在 $t\to0$ 可直接用 (2) 的极限和闭性。

## 交叉型与共轭

对任意有界剖面 $g$ 及实 $s,t$，有
$$
 \begin{aligned}
  (U(t)U_{sg})^*M^2(U(t)U_{sg})
     &= M^2+4t d+s Z_g+4t^2h+4ts\,\mu(xg')+s^2\Gamma_g,\\
  U(-t)dU(t)&=d+2t h,\\
  U_{sg}^*dU_{sg}&=d+s\,\mu(xg'),\\
  U(-t)Z_g U(t)&=Z_g+4t\,\mu(xg').
 \end{aligned}                                                       \tag{5}
$$
首式用 $tp_j+sg$ 和同一图极限。其余比较一次系数，$U_{sg}$ 与 $U(t)$ 强对易且都保型域。特别地，$i[d,\mu(g)]=\mu(xg')$ 作为连续型，左边按 $\mathcal V$ 上可微的有界剖面群读。$\mu(g)$ 保 $\mathcal V$ 来自 (1) 的图域论证和与 $h$ 强对易。这里 $\mu(xg')$ 受 $\|g'\|_\infty\sqrt h$ 控制。

回到含 $Y$ 的空间，$Q=b(Y^2+h)$，$a=(-\partial_Y^2+M^2)/(2b)$。在 $b$ 正紧带上，取
$$
       \mathcal V_Q=\operatorname{Dom}\sqrt a\cap\operatorname{Dom}\sqrt Q .
$$
这时 $e^{icQ}$ 保持 $\mathcal V_Q$，在该域有
$$
     e^{-icQ}a e^{icQ}=a+2cD+2c^2Q,\qquad
     D=\tfrac12(Yk+kY)+d,\quad k=-i\partial_Y .                      \tag{6}
$$
因为横向乘子 $e^{icbY^2}$ 给 $k\mapsto k+2cbY$，内部在 (3) 取 $t=cb$。任意正 $b$ 可用正紧带穷尽，由二次式的正性 $|D(v,v)|\le\sqrt{2}\|\sqrt a v\|\|\sqrt Qv\|$，分解积分收敛。以 $D$ 的同一形式在 $\ker b$ 上取零，(6) 成立于整个公共型域。

## 边界

这里仅有 (6) 的**型**等式。不能直接作为 [径向保楔 (2)](../loss/radial.md) 的算子核。$U(t)$ 是长度平方的酉群，尚未由 (3) 或 (5) 构造一阶型 $d$ 的自伴实现。
