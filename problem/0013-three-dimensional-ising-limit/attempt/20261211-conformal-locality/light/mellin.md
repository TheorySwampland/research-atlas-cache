# 长度平方的全质量谱与磁投影

在实际切线的任一非空紧伸缩不变集上选一份 02 [磁权 (1)][weight]，记 $d=1/2+\delta$，$\nu=1-\delta$，$0<\delta<1/4$。采用增广网上的 02 [磁参考波][scalar]、[长度乘子 (1)][symbol]、[质量图 (2)][variance]，03 [抛物线 (3)–(4)][parabola]以及[正长度](../midpoint/exclude.md)的候选输入。下面的结论是全频率的恒等式。不假设实际轨道各自有齐次性，也不预设 $\kappa$ 保持单磁空间。

## 记号及结论

写 $J$ 为共同磁嵌入，$d\rho=c_\delta m^{2\delta-1}dm$，$c_\delta=(2\pi\Gamma(2\delta))^{-1}$，$M$ 为全内部质量，$\kappa=\Lambda^2$ 为真长度平方。对数质量坐标 $x=\log M$ 取 Lebesgue 测度，单位磁方向记为 $\mathbf e$。也就是 $J a$ 在此为 $\sqrt{c_\delta} e^{\delta x}a(e^x)\mathbf e$。这是几何伸缩的谱表示，沿 $x$ 平移，参见 02 [红外中心 (1)][boundary]。在整个内部空间可直接以带伸缩作用的正质量谱作同样的常重数表示，或只对下列波的伸缩闭包用平移谱密度。内积第二槽线性。涉及实波时可先在实化的空间取闭包再复化。

置
$$
 \begin{gathered}
     U=J[(1+m^2)^{-1}]=u\mathbf e,\qquad
     u(x)=\frac{\sqrt{c_\delta}e^{\delta x}}{1+e^{2x}},\qquad
     f(x)=e^x u(x),\\
     v=\kappa U,\qquad w=Mv,\qquad
     \widehat a(t)=\int e^{-itx}a(x)\,dx,\qquad
     v_e(x)=\langle\mathbf e,v(x)\rangle .
 \end{gathered}
$$
$\mathfrak m$ 为真实长度对参考长度的上半平面向量乘子。对 $k=1,2$ 记
$$
 \begin{aligned}
 B(z)&=z^2+\nu^2,\qquad
 R_k(z)=\langle\mathfrak m(\bar z+ki),\mathfrak m(z+ki)\rangle
                  \qquad(|\Im z|<k),\\
 F(z)&=B(z)R_1(z),\qquad T(z)=B(z+i)B(z-i)R_2(z),\\
 A_u(z)&=\frac{\pi^2c_\delta}{2(\cosh\pi z-\cos\pi\delta)},\qquad
 A_f(z)=\frac{\pi^2c_\delta}{2(\cosh\pi z+\cos\pi\delta)} .
 \end{aligned}
$$
这些函数实轴上为实，偶。$F$ 正是 03 所用乘子，$A_u,A_f$ 在实轴上是 $\lvert\widehat u\rvert^2,\lvert\widehat f\rvert^2$。几乎处处实 $t$ 有
$$
 \boxed{\begin{aligned}
   \widehat w_e(t)&=-F(t)\widehat f(t),&
   \|\widehat w(t)\|^2&=\big(4F(t)+\Re T(t+i)\big)A_f(t),\\
   \widehat v_e(t)&=-F(t-i)\widehat u(t),&
   \|\widehat v(t)\|^2&=T(t)A_u(t).
 \end{aligned}}                                                   \tag{1}
$$
下边值按几乎处处的非切向极限。特别是两图在磁方向以外的量都被同一份长度乘子确定，必要条件为
$$
            4F(t)+\Re T(t+i)-F(t)^2\ge0,\qquad
            T(t)-|F(t+i)|^2\ge0 .                                  \tag{2}
$$
第二条也直接由 $\|\mathfrak m(t)\|=1$ 得出。第一条比较的是高度一与高度三，$\Re T(t+i)$ 中的两个因子不是范数平方。

## 预解式平移

令 $\tau_l a(x)=a(x-l)$，$U_l=J[(e^{2l}+m^2)^{-1}]$，$v_l=\kappa U_l$。换单位得
$$
       U_l=e^{(\delta-2)l}\tau_l U,\qquad
       v_l=e^{(\delta-4)l}\tau_l v .
$$
暂记 $\Phi=J1$，作为质量一阶图上的泛函。按 02 [质量图 (2)][variance]的证明，$v$ 在此图且 $\langle\Phi,v\rangle=0$。确实先用有界剖面 $\mu(x_{\rm pos}^2/(1+x_{\rm pos}^2/n^2))$ 替代 $\kappa$，它消去 $\Phi$，再按图收敛。写 $D_l(a)=\langle\tau_l a,a\rangle$。因 $\Lambda U_l=e^{(\delta-3)l}\tau_l\Lambda U$，
$$
 \begin{aligned}
    K(l)&=D_l(\Lambda U)=e^{(3-\delta)l}\langle U_l,v\rangle\\
        &=-e^{(1-\delta)l}\langle M U_l,Mv\rangle
         =-\langle\tau_l f,w_e\rangle .
 \end{aligned}                                                     \tag{3}
$$
这里用的是 $e^{2l}U_l+M^2U_l=\Phi$，没有交换 $M$ 与 $\kappa$ 的次序。在实化空间 $K$ 偶。

对同一有界剖面的二重对易子，在左右分别放 $U_l,U$。两枚源项都为零，两个常数相加后取半。按 02 同一证明传极限，$\Gamma(\kappa,\kappa)=4\kappa$，故
$$
 \begin{aligned}
    4\langle U_l,\kappa U\rangle
       &=\langle Mv_l,Mv\rangle+\tfrac{1+e^{2l}}2\langle v_l,v\rangle ,\\
    4 K(l)&=D_l(w)+\cosh(l)\, D_l(v).
 \end{aligned}                                                     \tag{4}
$$
这步使用不同参数的两个预解式。只在共同参数上求导不能直接代替该极化。

## 两次长度平移

按 02 [闭曲线 (4)][contour]的相位约定，把 $U$ 搬到参考对数长度的 Fourier 变换为
$$
        b(z)=2^{-1-iz}\sqrt{c_\delta}\,
             \Gamma((\delta-iz)/2)\Gamma(1-(\delta+iz)/2).
$$
实轴用 Beta 积分。上侧可由正实热核表示再作 Mellin 积分得到，或用预解式任意固定阶长度图延拓。真实对数长度中 $U$ 的变换是 $\mathfrak m(z)b(z)$。乘 $\Lambda^k$ 对应 $z\mapsto z+ki$，几何伸缩在该坐标的平移方向与对数质量相反。用实波范数的偶性，得
$$
 \begin{aligned}
    \widehat K(t)&=R_1(t)|b(t+i)|^2= F(t)A_f(t),\\
    \widehat{D_{\cdot}(v)}(t)&=R_2(t)|b(t+2i)|^2=T(t)A_u(t).
 \end{aligned}                                                     \tag{5}
$$
事实上 $\widehat f(t)=\pi\sqrt{c_\delta}/(2\sin(\pi(1+\delta-it)/2))$，且 $b(t+2i)=(\delta-it)(2-\delta-it)b(t)$。由 (3) 及偶性，$\overline{\widehat f(t)}\widehat w_e(t)=-F(t)A_f(t)$。再沿 $-1<\Im z<0$ 移下去，$\widehat w_e(t-i)=\widehat v_e(t)$。内带可用 $v,w\in L^2$ 和 Cauchy，实边与下边按 $L^2$ 收敛，等式由条带唯一性成立。

对 (5) 第二行作相反方向的两次单位移线。$T A_u$ 在 $|\Im z|<2-\delta$ 内全纯，$\pm i\delta$ 两极被 $B(z+i)B(z-i)$ 抵消，闭内带的远端有多项式乘 $e^{-\pi|\Re z|}$ 上盖。因而 (4) 的末项可直接取 Fourier 变换，
$$
       \widehat{\cosh(\cdot)\,D_{\cdot}(v)}(t)
           =\Re\big(T(t+i) A_u(t+i)\big)=-A_f(t)\Re T(t+i).
$$
与 (5) 第一行合用，证得 (1)。同一极化还可写成
$$
       D_l(w+2f\mathbf e)+\cosh(l)\,D_l(v)=4D_l(f).                  \tag{6}
$$
在等距长度等于参考长度的情形 $F=B$，$T=B(\cdot+i)B(\cdot-i)$，(2) 的两个差均为零。

## 红外读数

设另有 $M^{-\delta-\epsilon}v$ 平方可积，或仅有此条件投到共同磁方向后的版本，$\epsilon>0$ 可减小。则 $F$ 偶全纯延拓到 $|\Im z|<1+\delta+\epsilon$ 且
$$
                        F(i(1+\delta))=0 .                          \tag{7}
$$
事实上 $-F(z-i)=\widehat v_e(z)/\widehat u(z)$ 在 $-\delta-\epsilon<\Im z<1$ 上依右边延拓，$1/\widehat u(z)=2\sin(\pi(\delta-iz)/2)/(\pi\sqrt{c_\delta})$ 在 $-i\delta$ 简单为零。更一般地，若低质量端 $v_e(x)-b_0\sqrt{c_\delta}e^{\delta x}$ 满足该负图，则 $F(i(1+\delta))=-b_0$。参考情形恰给 $b_0=4\delta$。

这个零点不同于自动成立的 $F(i(1-\delta))=0$。目前不能把每固定 $q>0$ 对 $(1-\mu(\cos(qx_{\rm pos})))U$ 的负图上界不加控制地除以 $q^2$ 并令 $q\downarrow0$。也没有仅凭 (2) 排除 (7)。

[weight]: ../../20261211-ising-c4-02-entropy/weight.md
[scalar]: ../../20261211-ising-c4-02-entropy/scalar.md
[symbol]: ../../20261211-ising-c4-02-entropy/loss/symbol.md
[variance]: ../../20261211-ising-c4-02-entropy/front/variance.md
[boundary]: ../../20261211-ising-c4-02-entropy/front/boundary.md
[contour]: ../../20261211-ising-c4-02-entropy/front/contour.md
[parabola]: ../../20261211-ising-c4-03-even-channel/support/parabola.md
