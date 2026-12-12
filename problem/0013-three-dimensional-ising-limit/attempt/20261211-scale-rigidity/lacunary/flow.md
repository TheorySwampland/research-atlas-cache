# 弯曲真面与二次权半群的二阶差

沿用[二次权谱隙](trap.md)、[正高度磁点](pole.md)的设定。另用[二次权入口 (4)](../traceprobe/bracket.md)、[速度环带 (6)](../traceprobe/velocity.md)及 t13v [仿射公式 (1)](../../20261211-ising-kac-fold/generator/loss.md)。各前提仍待独立复核。

令
$$
     q(y)=a+\ell\cdot y+\tfrac12 c_q |y|^2
$$
为全平面严格正的权，允许正常数。非恒定时它是[谱隙稿](trap.md)中某枚 $q_{r,x}$ 的正常数倍。记对应闭型算子为 $T_q$，常数时 $T_q=q H$。置 $E_q(s)=e^{-sT_q}$，$s>0$。对光滑紧支面窗 $f$，令
$$
        U_{s q}(f)=\int f(x)u_{s q(x)}^x\,d^2x,\qquad U_0(f)=\xi(f).
$$
这里 $U_{s q}$ 在原来的三维场中读取真实图形，再投到高度零的完整面。图形以 $d^2x$ 作坐标测度。定义
$$
     A_{p,q}(f)=
           \xi(-\operatorname{div}(f q\nabla p))+c_p V(q f),
$$
$p$ 也取上述权，$V$ 为[真面速度](../traceprobe/velocity.md)。

## 强展开

以下均为 $\mathcal H$ 中的强极限，
$$
 \boxed{\quad U_{s q}(f)-E_q(s)\xi(f)
                         =\tfrac{s^2}2 A_{q,q}(f)+o(s^2).\quad}     \tag{1}
$$
在两段正时间上还可将两种次序直接相减，
$$
 \boxed{\quad
    \frac{E_p(s)E_q(s)-E_q(s)E_p(s)}{s^2}\,\xi(f)
              \ \longrightarrow\ A_{q,p}(f)-A_{p,q}(f).
          \quad}                                                   \tag{2}
$$
右侧是[共同代数 (1)–(3)](../traceprobe/common.md)的导子 $\mathcal D_{q,p}\xi(f)$，按双线性展开理解。两权的二次项为同一多项式的常数倍，故二次项彼此的交换自动消去。这里并未把原始磁窗放进 $H$ 或 $T_q$ 的算子域。

特别地取 $p=1$、$q=(1+|y|^2)/2$，则 (2) 的极限为
$$
                     \xi(-\operatorname{div}(x f))+V(f) .
$$
仿射权可写成两枚严格正二次权之差，故也能用几个这样的强交换极限线性表示特殊共形导子在磁窗上的值。这个表示只涉及正时间的收缩算子。

## 变化高度的入口

先证以下三个极限，允许 $d$ 在 $q+\tau p$、$0\le\tau\le1$ 的族中变化，
$$
 \begin{aligned}
       U_{s d}(f)&\longrightarrow\xi(f),\\
       s\int f(x)H u_{s d(x)}^x\,d^2x&\longrightarrow0,\\
       s^{-1}\int f(x) Q_x u_{s d(x)}^x\,d^2x
                    &\longrightarrow V(d f),\qquad
                        Q_x=L_{|y-x|^2/2}.
 \end{aligned}                                                     \tag{3}
$$
收敛对 $\tau$ 一致。

先让高度为常数 $s v$，$v$ 取包含全部 $d(\operatorname{supp} f)$ 的正紧区间的稍大邻域。前三个被积向量作为 $x$ 的函数，分别与任意同一紧集内的光滑面窗 $b$ 积分。对前两个，积分后为 $P_{s v}\xi(b)$ 和 $s H P_{s v}\xi(b)$，由谱定理关于 $v$ 的零至二阶导数的范数都至多 $C\|b\|_\infty$。常高度时极限分别为 $\xi(b),0$。

第三个积分记为 $s^{-1}Y_{sv}(b)$，其中 $Y_t(b)=\int b(x)Q_x u_t^x\,d^2x$。它在常高度的极限为 $v V(b)$。其零至二阶 $v$ 导数同样有上盖 $C\|b\|_\infty$。核对这里不需要 $b$ 的导数。按[二次权入口 (4) 的证明](../traceprobe/bracket.md)，对 $j=0,2$ 以磁端 $t^j \partial_t^j X(x,t)/g_X(t)$ 的同尺度有界壳作替身，估计 $t^{j-1}Y_t^{(j)}(b)$。中心一档付 $C\|b\|_\infty t g_X(t)$，外部距离 $R$ 的二幂档按[速度环带 (6)](../traceprobe/velocity.md)在 $R\le1$ 时付 $C\|b\|_\infty Rg_X(R)$，$R\ge1$ 时付 $C\|b\|_\infty R^{\rho/2}g_X(R)$，其中 $\rho<1$。环带的 Fourier 展开只在通量端，磁端只需绝对值上盖。这些费用一致可和。$j=1$ 在稍大 $v$ 区间用一阶差分及二阶上盖即可。

将上述三个被积向量分别乘一枚关于 $v$ 的光滑截断，在所有所需高度等于一，再在更大区间作周期 Fourier 展开。对每个固定 $s>0$，向量在 $v,x$ 的相关紧集上光滑，来自正高度点壳和二次权通量对该壳的连续作用。故可以先令 $v=d(x)$ 再逐项积分。第 $n$ 个系数与 $x$ 窗
$$
                    b(x)=f(x)e^{2\pi i n d(x)/L}
$$
配对，$L$ 为所选周期。按刚才的二阶导数上盖，先只在 $v$ 分部积分两次，该项的二次范数至多 $C(1+|n|)^{-2}\|f\|_\infty$。对固定 $n$，窗族在上确界范数中紧，故逐项极限也对 $\tau$ 一致。最后将极限的标量 Fourier 级数相加，利用 $V$ 在固定支撑上的同一上确界范数界，得到 (3)。上述证明也允许积分窗在有限个固定光滑窗的有界线性组合中变化。

## 两段传播

对固定正高度 $t$，按仿射公式和二次权的中心平移，
$$
         (T_p-p(x)H)u_t^x
             =t\nabla p(x)\cdot\nabla_x u_t^x+c_p Q_xu_t^x.
                                                                    \tag{4}
$$
右侧的 $\nabla_x$ 只微分点的位置，高度保持不动。固定 $s>0$，令 $0\le h\le s$，$t(x)=s q(x)+h p(x)=s d(x)$。由 $\partial_t u_t^x=-H u_t^x$，
$$
 \begin{aligned}
 (\partial_h+T_p)U_{s q+h p}(f)
     ={}&-s\int\operatorname{div}(f d\nabla p)(x)u_{s d(x)}^x\,d^2x\\
       &+s^2\int f(x)d(x)\nabla p(x)\cdot\nabla d(x)\,H u_{s d(x)}^x\,d^2x\\
       &+c_p\int f(x) Q_xu_{s d(x)}^x\,d^2x .
 \end{aligned}                                                     \tag{5}
$$
第二行来自将固定高度的水平导数改成图形上的全导数。正高度紧段上可在 $T_p$ 图范数内积分，由相同壳代表及[二次权远尾](../traceprobe/bracket.md)。由 (3)，(5) 等于
$$
             s A_{p,q}(f)+h A_{p,p}(f)+o(s)
$$
且余项对整个短段一致。故以 $E_p(s-h)$ 左乘再积分，
$$
      U_{s(q+p)}(f)-E_p(s)U_{s q}(f)
           =s^2\big(A_{p,q}(f)+\tfrac12 A_{p,p}(f)\big)+o(s^2).
$$
同理对于单段从零起，$(\partial_h+T_q)U_{h q}(f)=h A_{q,q}(f)+o(h)$，先从正高度积分，再按强连续性抵达零即给 (1)。代入上面的两段公式，交换 $p,q$ 作差得 (2)。

尚未由两个这样的交换极限得到它们之间的李代数关系。若能在 $c_q>0$ 时把 (1) 的二阶主项全部定位为只依赖 $\operatorname{supp} f$ 邻域内的真实面记录，则由[速度判据](../traceprobe/local.md)可接尺度律。
