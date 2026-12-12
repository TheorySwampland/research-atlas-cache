# 共同磁空间外的质量残差下盖长度亏损

沿用[协变平均 (1)–(3)](average.md)与本端[共同磁波 (1)–(7)](../extension/line.md)。仍只在固定二点幂的伸缩不变概率 $\pi$ 上，按直积分读真实内部质量 $M$ 与长度 $\Lambda$。设 $L_0=I\mathcal B^*$ 是从一份 $L^2(\rho)$ 作共同磁长度嵌入，$W$ 是协变平均得到的第二份映射，
$$
          q=\int c(X)^2 d\pi(X),\qquad q^2\le\omega\le q,\qquad
                W^*W=\omega I .
$$
定义
$$
         T=L_0^*W,\qquad H=(I-L_0 L_0^*)W .
$$
下文的 $H$ 是**一枚共同标量磁窗**的正交残差，其中允许含随 $X$ 改变的磁分量。末节另列逐切线的精确差额。

## 两份乘子

按 02 [长度乘子 (1)](../../20261211-ising-c4-02-entropy/loss/symbol.md)与[共同磁波稿](../extension/line.md)，用 $x=\log R$，把参考输入 $f$ 换成
$$
             F(x)=\sqrt{c_d} e^{\delta x}f(e^x),\qquad
               G(x)=e^{-x}(\partial_x-\delta)F(x).
$$
以 $d\xi/(2\pi)$ 作 Fourier 积分。正长度坐标中的共同磁波乘子为 $m(\xi)$，上半平面全纯收缩，边值范数一。按同一长度和伸缩表示，$W$ 是乘固定向量 $e$，$\|e\|^2=\omega$。为核对，可扩大 02 所取的重数空间，加入 $W$ 的像。其投影到原重数空间以及余下分量都与所有长度谱投影及对数平移交织，所以均为常向量乘法。设
$$
           h(z)=\langle e,m(z)\rangle,\qquad
           D(\xi)=1-\|m(\xi+i)\|^2 .
$$
内积第二槽线性，$T$ 在实轴上的乘子为 $\overline{h(\xi)}$。

由[平均稿末节](average.md#共同等距与实际质量型)，对 $f$ 支撑在 $[0,S]$ 有
$$
       \left\langle W\mathbf1_{[0,S]}, L_0 f\right\rangle
                                  = q\int f\,d\rho .
$$
换到对数坐标，令 $S=1$，则
$$
               h(i\delta)=q,\qquad q\le \|m(i\delta)\|^2 .         \tag{1}
$$
确实 $f$ 取对数轴上的负半轴紧支光滑函数，$L_0 f$ 仍支在同半轴。与 $e^{\delta x}e$ 的配对是其 Fourier 变换在 $i\delta$ 的值再与 $e$ 配对，可先沿上半平面水平线移 Fourier 积分。得到第一式。由 $q^2\le\omega\|m(i\delta)\|^2$ 与 $\omega\le q$ 得第二式，包括 $q=0$。这里的 $i\delta$ 是一枚内部频率，不是沿正虚轴趋于无穷的极限。

## 两种残差

有
$$
 \boxed{\begin{aligned}
    \|H f\|^2
       &=\int (\omega-|h(\xi)|^2)|\widehat F(\xi)|^2\,\frac{d\xi}{2\pi},\\
    \|M H f\|^2
       &=\int (\omega-|h(\xi+i)|^2)|\widehat G(\xi)|^2\,\frac{d\xi}{2\pi}\\
       &\ge\omega\int D(\xi)|\widehat G(\xi)|^2\,\frac{d\xi}{2\pi}.
 \end{aligned}}                                                     \tag{2}
$$
第二式对整个参考质量型域成立，允许原点非零迹。第一式是正交分解。共同磁空间约化 $M$，因为在质量变量上 $I$ 交织全部质量谱乘子。由[平均稿 (3)](average.md)，$\|MW f\|^2=\omega\|G\|^2$。对 $\|M L_0 T f\|^2$ 正是[共同磁波 (5)–(7)](../extension/line.md)的下半平面计算。先对近零常数、无穷远消失的光滑 $f$，$\partial_x-\delta$ 后只余紧支函数，将 $T$ 的乘子 $\overline{h(\bar z)}$ 移至 $\Im z=-1$，再按型闭包。于是得到 (2)。在 $\omega>0$ 时第二式的两个来源可精确拆开，
$$
        \omega-|h(\xi+i)|^2
           =\omega D(\xi)+
                        \omega\|(1-P_e)m(\xi+i)\|^2,
$$
$P_e$ 是向 $e$ 方向的正交投影。第一项计及共同磁长度压缩，第二项计及长度表示的方向偏差。

若 $q>0$，任一非零质量型窗 $f$ 满足 $M Hf=0$，便有 $|h(\xi+i)|=\sqrt\omega$ 在正测度的集上成立。故 $h$ 由最大模原理为常数，且 $m$ 也恒为同一单位向量。于是 $L_0$ 完整交织长度，由[共同磁波稿末节](../extension/line.md#选回原题)的选择输入可判该不变概率的支撑。甚至只需在一个有限实频率处有 $\omega-|h(\xi+i)|^2=0$。上述充分条件尚未证明。

## 逐纤维磁投影

记 $P_X$ 为第 $X$ 条切线的全部单磁波在内部空间中的正交投影，$P_{\rm fib}$ 为其直积分。用
$\mathfrak g_X=I_X^*(W f)_X$，$\overline{\mathfrak g}=\int\mathfrak g_X\,d\pi(X)$。则
$$
        \|M H f\|^2
           = \|M(1-P_{\rm fib})W f\|^2
               +\int\!\!\int m^2|\mathfrak g_X(m)-
                             \overline{\mathfrak g}(m)|^2
                                              d\rho(m)\,d\pi(X).
                                                                    \tag{3}
$$
直接按三份正交空间分解，$M$ 在磁波中是乘 $m$。因此不能仅凭 (2) 将其右侧全额记在逐切线的非磁分量上。在 $q=0$ 时，协变平均本身为零，本页没有排除这一端点。
