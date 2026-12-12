# 类时双迹反交换分支的完整乘子

Lacia，ising-c4-07。采用[双迹全轴 (1)–(2)](diagonal.md)及其[无穷平均版本](aggregate.md)。额外要求[逆序稿 (1)](../reverse/log.md)的欧氏三迹形状
$$
     F=-{C\over9}\Delta_x\Delta_y\Delta_z (uvw)^{-1/2}
                              + b_0(uvw)^{-3/2},\qquad
       (u,v,w)=(|x-y|^2,|x-z|^2,|y-z|^2).                       \tag{1}
$$
实际代入只需相应严格虚时间序的三迹核给同一 Wightman 边值。对有正迹平均的不变概率，由[两内点 (1)–(2)](../reverse/pair.md)和[逆序稿的两份形状](../reverse/log.md#两份可能的标量形状)，只要单迹外波在严格类时双迹反交换上消失便有此前提。无穷总量时先直接要求 (1)，不要求给定任何 $K_*$ 的上盖。

## 两点质量比的全部读数

记 $p,l$ 为严格未来类时，$M^2=p^2,N^2=l^2$，$k=p-l$，$X=-k^2>0$，$s=\log(N/M)$。按[导数分裂的实单位](../orbit/descendant.md#归一与全部多项式)，有
$$
 \boxed{\begin{aligned}
  J(s)&={\pi_{\rm c}^2 b_0\over12}\min(1,e^{3s}),\\
  K_*&<\infty,\qquad b_0=-192 A K_*/\pi_{\rm c}^3 .
 \end{aligned}}                                                     \tag{2}
$$
第一行是全轴分布等式，没有附加对角项。第二行与[逆序稿 (5)](../reverse/log.md#一条零轴)独立复核。

核对导数项。按 $d^3p$ 计输出，取内两点差变量的实际 Fourier 变换，三个一次逆距的谱核为
$$
       8\int \delta_+(a^2)\delta_+((p-a)^2)
                             \delta_+((a-k)^2)\,d^3 a
                   ={4\over M\sqrt X\,N} .
$$
确实在 $p$ 静止系取 $a=M(1,\cos\theta,\sin\theta)/2$，头两份零壳给 $d\theta/(4M)$。写 $\tau=k^0=(M^2-X-N^2)/(2M)$，则 $a^0-\tau>0$，末项的辐角是 $-X-M\tau+M\sqrt{\tau^2+X}\cos\theta$。余弦系数的平方减常数项的平方恰是 $XN^2$。三份欧氏 Laplace 作用后乘 $C M^2 XN^2/9$。两枚内点换洛伦兹迹的负号相消，外腿保留欧氏迹。上减下的真实交换子换成 $\mathrm j\,U_X$ 还需乘 $8\pi_{\rm c}^2/M$，再除 $4i$，再乘 $-1/(2\pi_{\rm c}i)$，合为 $\pi_{\rm c}/M$。故此项贡献 $4\pi_{\rm c}C\sqrt X\,N/9$，在任意两份正质量紧带上一致趋零。即使 $N=M$ 也没有丢失对角质量。

第二项由[每条边的 Fourier 核 (4)](../orbit/nested.md#各边的-fourier-核)给
$$
        {\pi_{\rm c} b_0\over M}
            \operatorname{Vol}\{c:0\prec c,\ c\prec p,\ c\prec l\}.
$$
在 $p$ 静止系令 $X\to0$，$p,l$ 的差成为零向或零，此时两菱形嵌套。特征函数除零测边界外收敛，且在正质量紧带上一致有界支撑。极限体积为 $\pi_{\rm c}\min(M,N)^3/12$。这给 (2) 第一行，除以 $M^2$ 的约定见[全轴结论](diagonal.md#结论)。该连续函数在零处的 Cauchy 窗极限是函数值，用该稿 (2) 即得第二行。

## 从全轴反演

写 $\gamma=3/2$，$\beta=256 A K_*/\pi_{\rm c}$，$r_n=\gamma+2n$。则有常数 $c$ 使
$$
 \boxed{\begin{aligned}
   \mathcal D(\xi)
     &=\mathcal D(0)+\beta\int_0^\infty
                (1-\cos(s\xi)){e^{-\gamma s}\over\sinh^2s}\,ds,\\
   A D(\xi)
     &={c\over\xi^2+\gamma^2}
            +\beta\sum_{n\ge1}{r_n\over(n+\gamma)(\xi^2+r_n^2)},\\
   c&=\mathcal D(i\gamma)
      =\mathcal D(0)-\beta\int_0^\infty
                   {(1-e^{-\gamma s})^2\over2\sinh^2s}\,ds .
 \end{aligned}}                                                     \tag{3}
$$
前两行先在实频率成立，右端给到第一对极点的延拓。第一行在 $|\Im\xi|<7/2$ 全纯。若再用[逆序稿 (5)](../reverse/log.md#一条零轴)的正实虚度校准，则
$$
                         c={32\pi_{\rm c}^2\over9} C .              \tag{4}
$$
$C$ 是 (1) 的同一系数。式 (2) 本身还不能定 $c$。

确实，$J=e^{3s/2}\sinh^2 s\,\mathfrak d/8$，故
$$
                  s^2\mathfrak d(s)
                     =-{\beta\over2}
                           {s^2 e^{-\gamma|s|}\over\sinh^2s}
$$
作为温和分布。先以紧测试乘 $e^{-3s/2}(s/\sinh s)^2$，再用右侧的衰减即可。过到 Fourier 一侧，$\mathcal D''(\xi)$ 为 $\beta\int_0^\infty s^2 e^{-\gamma s}\cos(s\xi)/\sinh^2s\,ds$。两次积分及偶性给第一行。这里若只有离零跳跃，会多出一个未定二次项。再展开 $1/\sinh^2s=4\sum_{n\ge1}n e^{-2ns}$，利用
$$
       \int_0^\infty
       e^{-r_n s}\big(\cosh(\gamma s)-\cos(\xi s)\big)ds
          ={r_n(\xi^2+\gamma^2)\over
                    (r_n^2-\gamma^2)(r_n^2+\xi^2)}
$$
以及 $r_n^2-\gamma^2=4n(n+\gamma)$，得 (3)。特别在 $s\ne0$，$AD$ 的逆 Fourier 核就是
$$
            {c\over2\gamma}e^{-\gamma|s|}
                  +{\beta\over2}\sum_{n\ge1}
                             {e^{-(2n+\gamma)|s|}\over n+\gamma}.
   \tag{5}
$$
等式也在全轴按一次可积核成立，因为和式的各项一次范数可和。

为核对 (4)，固定 $M>0$，在[迹损失 (2)](../orbit/deficit.md)令 $r\to\infty$。对数坐标下的输入波是 $h_r(x)=e^{3x/2}/(e^{2x}+r^2)$，$x=\log M$。由 (3) 第一行，
$$
   \mathcal D(-i\partial_x) h_r(x)
        =\mathcal D(0)h_r(x)+\beta\int_0^\infty
          \left(h_r(x)-{h_r(x+s)+h_r(x-s)\over2}\right)
                                 {e^{-\gamma s}\over\sinh^2s}\,ds.
$$
这是绝对收敛的二阶差分，Fourier 反演合法。乘 $r^2$ 后，小 $s$ 用二阶导数的紧区间上盖，大 $s$ 用 $r^2 h_r(x\pm s)\le e^{\gamma(x\pm s)}$，得极限 $c e^{\gamma x}$。故 $W(M,r)/r^2\to c/16$。与[逆序稿 (5)](../reverse/log.md#一条零轴)的 $2\pi_{\rm c}^2 C/9$ 相较即得。
