# 两份零长度 Weyl 表示相等

采用[窄窗零旋转 (1)](rotation.md)、[混合交换子 (1)–(4)](mixed.md)及其候选输入，另用 08 [连续剖面与对偶 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/ward/profile.md)。仍是单条实际磁切线，不对切线平均。完整纵动量为 $b$，单粒子纵动量写 $p$。记 $\mathcal K_0$ 为[零长度一粒子层](../horizon/weyl.md)，$\mathcal T$ 取[能量稿](../horizon/energy.md)的加权参数空间。

## 结论

在完整 Hilbert 空间上，
$$
 \boxed{\quad
      K(x,z)=\langle x,z\rangle 1\quad(x,z\in\mathcal K_0),
         \qquad
      W^+(x)=W^-(x)\quad(x\in\mathcal T).
       \quad}                                                       \tag{1}
$$
因此若 $f\in L^2(dY;\mathcal L)$ 为内部实向量值，支在闭横窗 $F$，$h$ 为实光滑紧支纵窗，$x(p,Y)=ip\,\widehat h_+(p)f(Y)$，则该共同酉在两侧按同一个纵窗局域。特别地若
$$
       \operatorname{supp} h\subset[v_-,v_+],\qquad
       g_-|_F\le v_-,\qquad g_+|_F\ge v_+
$$
且 $g_\pm$ 为有界连续实剖面，则
$$
        W^\pm(x)\in\mathcal M(W_{g_-})\cap\mathcal M(W_{g_+})'.
                                                                    \tag{2}
$$

## 在高纵动量读出常数

先固定两份内部实向量值的 $f,g$，有共同有界横窗 $F$。选 $h\in C_c^\infty((-1,1))$ 实且 $\int_{\mathbb R}|\widehat h_+(s)|^2 ds=1$，令
$$
        h_n(v)=n^{-1/2}e^{-inv}h(v),\qquad
        u_n(p)=ip\,\widehat h_{n,+}(p)
              =ip\,n^{-1/2}\widehat h_+(p-n),\qquad
        \widetilde u_n(p)=ip\,n^{-1/2}\widehat h_+(p+n).
$$
在 $L^2(dp/p)$ 中，$\|u_n\|\to1$，其在任一固定有界带的质量趋零，$\|\widetilde u_n\|$ 任意幂快降。写
$$
               x_n=u_n f,\qquad z_n=u_n g .
$$
用上一页 (1) 和同一页[开楔之间的矩阵元](rotation.md#开楔之间的矩阵元)的 $C,D$，此处 $v_\pm=\pm1$，得到
$$
      \langle D\Omega,K^0(f,g) C\Omega\rangle
                         =\lim_{n\to\infty}\langle D x_n,C z_n\rangle .
                                                                    \tag{3}
$$
说明横窗不缩时的使用。对实部和虚部分别用[实测试的楔定位](../horizon/energy.md#测试类与延拓)，生成元的相应复组合在 $\mathcal E$ 上正是
$$
          A_{\sigma,n}(f)=c_\sigma^*(x_n)+c_\sigma(\widetilde u_n f).
                                                                    \tag{4}
$$
$D x_n=A_{+,n}(f)D\Omega$，$C z_n=A_{-,n}(g)C\Omega$。对任何固定 $\xi\in\mathcal E$，$c_\sigma(x_n)\xi\to0$，同样适用于 $z_n$ 和两枚带波浪号的参数。确实仅 $p\in[n/2,2n]$ 需要考虑，余带在[图界 (3)](rotation.md#紧带上湮灭一枚弱零参数)中求和趋零。在这一主带，(3) 的图上盖一致，且作用在每个固定带限输入上最终为零。带限输入于 $\mathcal E$ 稠密，故得结论。两枚产生作用一致有界于固定 $\mathcal E$ 输入。现在与上页 (4) 相同，交换一枚产生和一枚湮灭，余下湮灭项趋零，即得 (3)。

还有一项真空波性质。对固定的实 $s$，
$$
      \|(e^{isa}-1)x_n\|+\|(e^{isa}-1)z_n\|\longrightarrow0 .
                                                                    \tag{5}
$$
因为 $a=(k^2+M^2)/(2p)$，可先把 $f,g$ 在横动量 $k$ 和质量 $M$ 上取共同的有界截断，此时由 $p$ 逃到无穷直接得到。截断误差由 $\sup_n\|u_n\|$ 统一控制。这里的截断只在完整空间计算 (5)，不要求截后仍在零长度子空间。

## 使两枚局域观测都在一个剖面楔中

固定 $s>0$，取 $C$ 在 $u<0,\ v>2$ 的一个紧含小菱形中。取 $D$ 在 $s/2<u<3s/4,\ -3<v<-2$ 内的一个小菱形中，其横坐标距 $F$ 充分远。令
$$
           C_0=\operatorname{Ad}e^{-isa} C,\qquad
           D_0=\operatorname{Ad}e^{-isa} D .
$$
则有一份实有界连续剖面 $g_0$，在 $F$ 取常值 $3/2$，使
$$
                     C_0,D_0\in\mathcal M(W_{g_0}) .                \tag{6}
$$
确实两小菱形平移后都在 $u<0$。$C_0$ 的 $v>2$，用 $g_0\le3/2$ 即可。$D_0$ 的 $-u<s/2$ 且 $v>-3$，可先选横距使
$$
                 v+\frac{(y-r)^2}{-2u}>2
                    \qquad(r\in F\text{ 的一份固定小邻域}) .
$$
在该邻域之外让 $g_0=-4$，在内连续过渡即可。按 08 [剖面域 (1)](../../20261211-ising-c4-08-even-spectrum/cut.md)得 (6)。这样的 $C\Omega$ 与 $D\Omega$ 仍分别稠密。

在整个 $F$ 上，$g_0$ 高于 $h_n$ 支撑。故 (4) 中的负侧场的两份实生成元从属于 $\mathcal M(W_{g_0})'$。具体先在 $v<3/2$ 的平移负楔，由[支撑代数 (1)](../horizon/algebra.md)和模共轭知 $V_{g_0-3/2}$ 在该侧的 $F$ 代数上作用恒等，再用剖面对偶。于是
$$
 \begin{aligned}
     \langle D x_n,C z_n\rangle
       &=\langle D_0 x_n,C_0 z_n\rangle+o(1)\\
       &=\langle\Omega,D_0^* C_0
                    A_{-,n}(f)^* A_{-,n}(g)\Omega\rangle+o(1)\\
       &\longrightarrow \langle f,g\rangle
                                  \langle D\Omega,C\Omega\rangle .
 \end{aligned}                                                      \tag{7}
$$
首行恰由 (5) 给出。第二行在两份实生成元上分别移动对易的有界算子，乘积在真空上有定义，因为它们在共同 Fock 子空间是通常的线性场。最后一行用
$$
    A_{-,n}(f)^* A_{-,n}(g)\Omega
        =\|u_n\|^2\langle f,g\rangle\Omega+
                                 c_-^*(\widetilde u_n f) z_n ,
$$
后一项是范数至多 $\sqrt2\,\|\widetilde u_n f\|\|z_n\|$ 的二粒子波。这个计算只在 Fock 子空间用到两侧相同。

由 (3)、(7) 和两边稠密性，$K^0(f,g)=\langle f,g\rangle1$。先作复张成，再让横窗穷尽，按[窄窗稿 (1)](rotation.md)及简单张量的二次稠密性得到 (1) 首式。

## 从交换子到酉

固定一枚支在 $p\in[l,L]$、$l>0$ 的参数 $x$，令 $B=c_+(x)-c_-(x)$。由同侧交换子及 (1) 首式，在带限输入上 $[B,B^*]=0$。$B$ 使 $b$ 至少下降 $l$，故在每个带限向量上是幂零的。又
$$
            \|B\xi\|^2=\langle \xi,B^*B\xi\rangle
                \le\|\xi\|\|B^*B\xi\|
                =\|\xi\|\|B^2\xi\| .
$$
最后一步对向量 $B\xi$ 用 $B,B^*$ 等范数。对 $B^j\xi$ 反向递推得 $B\xi=0$，故 $B^*\xi=0$。两侧自伴生成元在带限向量上于是相等。由[整解析向量 (4)](mixed.md)的上盖，两份指数作用也相等，最后用 $\mathcal T$ 的强连续性。此即 (1) 次式。

对 (2) 下界用正侧，将常纵移 $v_-$ 换成 $g_-$ 时，只需用 $V_{v_--g_-}$ 在该侧代数的作用。其剖面在 $F$ 上非负，把负部改为零不改变作用，故有向内包含。上界用负侧和反向不等式。两者因 (1) 得在同一酉上成立。

**范围。** (2) 使这类酉在任意包含 $\{(0,v,y):v\in\operatorname{supp}h,\ y\in F\}$ 的开菱形中的定位成为可进一步检验的问题。它尚未给出该集合在每个方向的外楔定位，也未由两侧相等推出内部零长度投影与质量交换。
