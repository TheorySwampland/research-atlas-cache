# 信号强度与桥强度同时变化

固定两条各自收敛的格距列。采用[只改第二边际 (1)](conditional.md)的候选前件与符号，$s$ 为弱信号系数，$\lambda=1/r$ 为桥强度。令
$$
         D_{\rm f}=I((U_A,V_A);(U_B,V_B)).
$$
全文一律先将格距送零。所有随后极限对格距内层的上、下极限都适用。$s\downarrow0$ 与 $\lambda\to\infty$ 可任意联动。等价地，可沿这两个参数的任何序列，再为每一对参数挑充分细的格表逼近所用上下极限。这里不声称一致于未给定收敛率的三重极限。

## 门槛

两枚体切线不同，令 $k$ 为首次不同的面矩阶数，差为 $M$。在标准白噪声 $W=(W_A,W_B)$ 上置
$$
 H_A(W)=
 \begin{cases}
        M_{AB}W_B/2, & k=2,\\
        \nabla_A\!\left(I_k(M)/(k\,k!)\right), & k\ge4,
 \end{cases}
$$
$H_B$ 交换两半定义。它们取值在各半的 $L^2$ 中。用 $W'$ 表独立白噪声。则
$$
 \boxed{\quad
  \lim_{s\downarrow0}\lim_{n\to\infty} D_{\rm f}(s,n,\lambda(s))=
  \begin{cases}
      0,&\lambda s^{2k}\to0,\\
      F(t),&\lambda s^{2k}\to t\in(0,\infty),\\
      +\infty,&\lambda s^{2k}\to+\infty ,
  \end{cases}
 \quad}                                                            \tag{1}
$$
其中
$$
 F(t)=I(W'_A+\sqrt t\,H_A(W);W_B\mid W_A)
        +I(W'_B+\sqrt t\,H_B(W);W_A\mid W_B),\qquad
                            0<F(t)<\infty .
$$
无穷一栏中还有定量加强
$$
   \lim_{s\downarrow0}\liminf_{n\to\infty}
    \frac{D_{\rm f}(s,n,\lambda(s))}
       {\min\{\log(1/s),\,\log(\lambda s^{2k})\}}
                            =+\infty .                             \tag{2}
$$
两枚体切线相同时，对任意 $\lambda(s)\to\infty$，(1) 左侧为零。故可以不用预知 $k$，例如 $\lambda=e^{1/s}$，同律时 $D_{\rm f}\to0$，异律时它超过任何固定倍数的 $\log(1/s)$。这个量只读普通正向互信息，格表上无须另作反向熵或条件互信息的扣除。

## 只看一半输出

由[正向分解](reverse.md#正向熵只给次线性项)与[剖面恒等式 (5)](../transport/section.md)，
$$
 D_{\rm f}= I(V_A;U_B\mid U_A)+I(V_B;U_A\mid U_B)+O(s^4).
$$
误差的两项由两份单层互信息支付。每份的 $O(s^4)$ 来自[面密度](../report.md)末节的行列式，跨块协方差的平方和为 $O(s^4)$，非高斯修正用白化密度比 $1+O_{L^2}(s^4)$ 的熵上界。也可直接用[反向熵稿 (3)](reverse.md)。

两律不同，设
$$
  Y_A=r^{-1/2}L_{AA}^{-1/2}(V_A-L_{AA}U_A),\qquad
  a_A(U)=E[Y_A\mid U]
       = r^{-1/2}L_{AA}^{-1/2}(L_{AB}U_B+v_A).
$$
保留 $U_A$ 时，$Y_A$ 与 $V_A$ 可互换。若 $\lambda s^{2k}\to0$，则[只改第二边际 (1)](conditional.md)给 $D(\pi\Vert\pi_0)=o(1)$。由该稿 (2)，$E\|v\|^2/r=o(1)$。参考桥给出的 $Y_A\mid U$ 协方差为 $I$，均值的平方期望也为 $o(1)$，因为 $k=2$ 用 $\|L_{AB}\|_{\rm HS}=O(s^2)$，$k\ge4$ 用格距上极限的 $O(rs^2)$。故对真实桥，
$$
 E D(\mathcal L(Y_A\mid U)\Vert\gamma_A)
  = E D(\mathcal L(Y_A\mid U)\Vert\mathcal N(a_A,I))
                     +\tfrac12 E\|a_A\|^2=o(1).
$$
第一项由参考桥熵作条件投影并改用真实条件均值后只会变小。上式控制 $I(Y_A;U_B\mid U_A)$，反向同理。

## 将两半分别白化

记 $P^\circ=P_{AA}\oplus P_{BB}$，$\xi=(P^\circ)^{-1/2}U$。这不混合两半。$\xi$ 对标准高斯的密度为 $1+O_{L^2}(s^2)$，见[反向熵 (3)](reverse.md)中同一证明，改为把全盘白化律换到分块坐标。$x=P^{-1/2}U$ 与 $\xi$ 的差有
$$
            \|x-\xi\|_{L^p(\mathsf P;H)}=O_p(s^2)
$$
于每个固定 $p<\infty$，因为两者间线性变换与恒等的 Hilbert–Schmidt 差为 $O(s^2)$。对固定阶混沌的 Hilbert 值梯度可用 Taylor 展开，先对有限坐标作，再用其各阶导数在固定次数范数的一致界，故把 $x$ 换成 $\xi$ 的二次范数误差也为 $O(s^2)$。

当 $\lambda s^{2k}$ 有固定正下界时，
$$
           E\left\|\frac{a_A(U)}{\sqrt{\lambda s^{2k}}}
                              - H_A(\xi)\right\|^2=O(s^{1/2}).      \tag{3}
$$
$k\ge4$ 时用[条件均值 (1)](conditional.md)，$L_{AB}$ 的项付 $O(rs^2/s^k)$ 的二次范数，$L_{AA}^{-1/2}=I+O_{\rm op}(s^2+r)$。$k=2$ 时用该稿 $E\|v\|^2=O(s^8)$ 及[Fisher 稿 (8)](../transport/fisher.md)，即 $s^{-2}L_{AB}=M_{AB}/2+O_{\rm HS}(s^2+r)$，仍指格距上极限。将 $U_B$ 换成 $\xi_B$ 作用于此 Hilbert–Schmidt 算子时只付 $O(s^2)$ 的二次范数。

## 有限正值

若 $\lambda s^{2k}\to t\in(0,\infty)$，则由[条件均值 (1)](conditional.md)和条件投影，
$$
 E D(\mathcal L(Y_A\mid U)\Vert\mathcal N(a_A(U),I))\to0 .
$$
以 (3) 改均值为 $\sqrt t H_A(\xi)$ 仍有该结论。格表以外补充标准坐标时，$U$ 的补空间独立，$Y_A$ 的补空间为与 $U$ 独立的纯噪声。故在同一可数白噪声坐标空间上，
$$
        (\xi,Y_A)\ \longrightarrow\
               (W,W'_A+\sqrt t\,H_A(W))\qquad\text{依总变差}.
$$
这是输入的总变差逼近、给定输入后的熵界及数据处理。更精确地，全部坐标的相对熵对 $\gamma\otimes\gamma_A$ 收敛到极限律相对同一参考的值 $t E\|H_A(W)\|^2/2$，由输入密度的二次逼近与真实条件均值的熵分解直接得到。$H_A(\xi)$ 的二次矩收敛由固定阶高斯混沌的四次矩及输入密度控制。

对任一保留坐标子组，相对熵也收敛。确实由链式法则，完整熵等于保留组熵加上给定保留组后其余坐标对其纯噪声参考的平均熵。两项都下半连续，第二项写成全律对“保留的本身边际乘余部纯噪声”的相对熵即可。因此 $I(Y_A;\xi_B\mid\xi_A)$ 收敛到 (1) 中第一项，按四项相对熵的差展开。另一半同理。

有限性由平方可积性与高斯平移公式得出。若第一项为零，则在给定 $W_A$ 后，$H_A(W)$ 的所有确定坐标均为常量，因为再给定 $W_B$ 的输出均值就是其乘 $\sqrt t$。与[无穷秩 (1)](rank.md)的非零 $B$ 向导数矛盾。$k=2$ 时可直接算 $F(t)=\log\det(I+t M_{AB}M_{BA}/4)$。

## 越过门槛后的下盖

令 $u=\lambda s^{2k}\to\infty$。给定 $U$ 的 $Y_A$ 协方差算子由[曲率 (4)](../transport/score.md)上盖于常数。取[无穷秩定理](rank.md)的两组 $N$ 枚测试，用 $f=(f_1,\dots,f_N)$ 表输出投影。由 (3) 得
$$
       E\|f^*Y_A/\sqrt u-f^*H_A(\xi)\|^2
                         \le C_N(s^{1/2}+1/u)=:\eta .               \tag{4}
$$
输入取 $\xi_B$ 在 $g_j$ 上的 $N$ 个坐标 $b$，其余输入记为 $w$。在标准高斯律下，$f^*H_A(\xi)$ 是关于 $b$ 的向量多项式，系数是 $w$ 的有限阶混沌。其导数矩阵按[无穷秩 (1)](rank.md)几乎处处可逆。

可选有限标签 $\ell(b,w)$，使标签零以外的总概率至少 $1/2$，且每个好标签下固定 $w$ 时 $b\mapsto f^*H_A(\xi)$ 有共同的逆 Lipschitz 上界。确实先在标准高斯律下限制 $|b|$、各多项式系数和导数矩阵逆的范数都在某个大界以内，使概率大于 $3/4$。用确定的统一二阶导数上界，把 $b$ 的球分为充分小的有限块，Taylor 公式给出所需逆界。$\xi$ 的总变差逼近保证同一选择的好概率仍至少 $1/2$。这里标签可依 $w$，数目和常数都不依赖 $s,n,\lambda$。

在真实白化坐标中，给定 $w$ 后 $b$ 的密度仍有统一上界，由第一边际的负对数 Hessian 两侧界及[信息稿 (4)](information.md)。故按[信息稿末节](information.md#从分块导出信息量)，用好标签概率 $p\ge1/2$ 及 (4) 的平均平方误差，
$$
     I(V_A;U_B\mid U_A)\ \ge\ I(f^*Y_A;b\mid w)
          \ \ge\ p\,\tfrac N2\log(p/\eta)-C_N .
$$
这里误差只在所有好标签上取一次平均，再用高斯熵界及 Jensen，把平均平方误差上盖为 $C_N\eta/p$。条件输入熵的额外损失至多为标签数的对数。由于 $\log(1/\eta)\ge \tfrac12\min(\log(1/s),\log u)-C_N$，$N$ 任意给出 (2)。

## 同律

当两条切线相同，[同律稿 (3)](equal.md)与其跨块估计给
$$
       \limsup_n E\|a_A(U)\|^2\le C r s^4 .
$$
另一方面，真实给定 $U$ 的条件律与其同均值同协方差高斯的平均相对熵至多 $C s^8$。这条界不必先送 $\lambda$ 极限。由[数值极限稿 (9)–(10)](../transport/limit.md)和[Fisher 稿 (2)、(5)–(6)](../transport/fisher.md)，条件 Cramér–Rao 正余项的迹至多为两边超过高斯的 Fisher 迹乘固定常数。用[条件高斯化的对数 Sobolev 界](../transport/response.md)即得。再把给定 $U$ 的高斯协方差 $rJ$ 换成 $rL$，所增平均相对熵至多为 $C E\|J-L\|_{\rm HS}^2\le C' s^8$，由统一正谱界与同一 Fisher 估计。故在每个固定 $s,r$ 上
$$
           \limsup_n I(V_A;U_B\mid U_A)\le C(r s^4+s^8),
$$
交换两边亦然，合并单层项即得 $D_{\rm f}$ 的格距上极限为 $O(s^4)$。这与仅先固定 $s$ 的[同律稿](equal.md)相容。

## 原格缺口

在格距极限先取的条件下，选定一个固定计划如 $\lambda=e^{1/s}$，只需对**每一对**收敛列证明 $D_{\rm f}$ 沿某个 $s\downarrow0$ 子列至多为 $O(\log(1/s))$，常数和子列可依赖这两列。如果改用每个固定幂 $\lambda=s^{-q}$，对于每个正整数 $q$ 的对应上盖也足够，反设时取 $q>2k$。这些上盖均未得到。
