# 类空拉开两尖时的乘积投影

ising-max-03，Lacia。固定题定实际切线及内菱形增广网。用[天球对易代数 (1)–(6)](sky.md)、[分角平移 (1)–(4)](island.md)及所列候选前件。角能量的 Lorentz 协变用[送远稿 (1) 后](../outgoing.md)。只要求普通物理真空聚簇。不取伸缩平均。

## 两弧可以接触

固定单位类空 $a$。置
$$
      f=(\ell_a)_+,\quad g=(-\ell_a)_+,\quad
      I=\{f=0\},\quad J=\{g=0\},\qquad f-g=\ell_a .
$$
$P_I$ 为整锥标准部分上天球能量只在 $I$ 的投影，$P_J$ 同理，均在 $1-E$ 上补零。两个闭弧的交只有两个固定角。每个固定角上的能量算子为零，因在固定能带上转动连续，任一向量在几乎每个转角的点质量为零，故在每个转角均为零。于是 $P_I P_J=|\Omega\rangle\langle\Omega|$。角区稿 (4) 的包含只需非严格号，因被移的开锥有严格余量。角区稿 (5) 用的共同剖面可取 $-tg$。所以该稿的对易和真空乘积证明仍成立。对两弧分别作不同物理平移时，用一侧平移的剖面乘连续窗，使之在另一弧恒为零，且在本弧内部逐点趋于一。所得酉强收敛，因端点无质量。两份相加即给同时搬运的酉。

沿用[两角稿 (1)](island.md)的等距
$$
     W:P_I\mathcal H\otimes P_J\mathcal H\longrightarrow E\mathcal H .
$$
可用 $\mathcal R(I),\mathcal R(J)$ 也可用 $\mathcal B(I),\mathcal B(J)$ 的乘积定义它。两份定义相同。确实 $J_+$ 将两份对易代数的限制送到 $\mathcal B$ 侧并保持真空，故 $\mathcal B$ 侧也彼此对易且有真空乘积。对 $X\in\mathcal B(I),Y\in\mathcal B(J)$ 先在 $Y\Omega$ 上以 $D\Omega,\ D\in\mathcal R(J)$ 逼近，交换 $X,D$，再逼近 $X\Omega$ 即得 $XY\Omega=W(X\Omega\otimes Y\Omega)$。$U_{-tf}$ 在此张量积上只将第二腿作物理平移 $-ta$。

## 乘积公式

$A,B$ 是原物理空间内任意两枚有界紧局域元。它们可以在整个时空中任取固定位置，无需保持 $E$。则
$$
 \boxed{\qquad
      U_{tf} E A\,\tau_{-ta}(B)\Omega
             \ \rightharpoonup\
           W(P_I A\Omega\otimes P_J B\Omega),\qquad t\to+\infty .
       \qquad}                                                       \tag{1}
$$
对 $v\in E\mathcal H$，这等价于
$$
     \lim_t\langle U_{-tf}v,A\,\tau_{-ta}(B)\Omega\rangle
             =\langle W^*v,A\Omega\otimes B\Omega\rangle .           \tag{2}
$$
右边将 $W^*v$ 看作完整两份物理空间的张量。取有限和并用真空的类空聚簇，得精确的强逼近误差
$$
  \boxed{\quad
    \inf_{A_j,B_j}\lim_t
       \left\|U_{-tf}v-\sum_j A_j\tau_{-ta}(B_j)\Omega\right\|^2
                      =\|(1-WW^*)v\|^2 .
      \quad}                                                        \tag{3}
$$
取遍任意有限项，每项固定，不随 $t$ 变。对固定和，等号左边取下确界前比右边多
$\|W^*v-\sum_j A_j\Omega\otimes B_j\Omega\|^2$。由内菱形真空循环可让所有 $A_j,B_j$ 均在同一个预给小菱形里。本式仍允许右边为正。

## 先看整锥内的两枚算子

取 $M=\mathcal M(V_+),\ N=EME|_E$。对任意 $C\in M'$，按两角稿 (4) 取 $C_t$，在这里 $O_t=\{x:\ell_x>-tf\}$，它包含 $V_+$ 和 $V_+-ta$。$C_t$ 与这两锥内的一切算子对易，限制在 $E$ 上为 $U_{-tf}(C|_E)U_{tf}$，且 $C_t\Omega=U_{-tf} C\Omega$。若 $A,B\in M$，
$$
  \langle C_t\Omega,A\tau_{-ta}(B)\Omega\rangle
          =\langle A^*\Omega,C_t^*\,e^{-it\mathcal P\cdot a}B\Omega\rangle .
                                                                    \tag{4}
$$
在 $A^*\Omega,B\Omega$ 都在 $E$ 的情形，右边等于
$$
           \langle U_{tf}A^*\Omega,C^* U_{tg}B\Omega\rangle .
$$
这里和下文内积在第二槽线性。下面先独立算这类矩阵元，再处理 (4) 中的非标准分量。

## 两种相反的角相位

对 $v,w\in E\mathcal H$，$T\in N'$，有
$$
       \boxed{\quad
  \langle U_{tf}v,T U_{tg}w\rangle
                  \longrightarrow\langle P_I v,T P_J w\rangle .
       \quad}                                                      \tag{5}
$$
先假设 $T$ 在一个保持 $V_+$、沿 $a$ 方向的 Lorentz 推进下算子范数连续。以标架变换取 $a=(0,1,0)$，移为
$a(u)=(\sinh u,\cosh u,0)$，记 $f_u,g_u$ 为相应的正、负部。由角协变，左边同时改为 $f_u,g_u$ 的误差随 $u\to0$ 一致于 $t$ 趋零。确实可将同一推进移到 $v,w,T$ 三处。只须在任意小的固定区间内以光滑平方权平均后证明含 $1-P_I$ 或 $1-P_J$ 的项趋零。

在每一份共同谱点 $\nu$ 上，$F_\nu(u)=\int f_u\,d\nu$ 凸且不降，$G_\nu(u)=\int g_u\,d\nu$ 凸且不升。因为
$$
  \lambda(u)=\sinh u-\omega_1\cosh u,\quad
  \lambda'(u)\ge e^{-|u|},\quad \lambda''(u)=\lambda(u),
$$
正负部在正值区的二阶导数均为正，折点导数向上跳。若 $v\perp P_I$，可先把 $v$ 截到
$\nu\{\ell_a\ge\epsilon\}\ge\epsilon$，再令 $\epsilon\downarrow0$。截后在充分小的固定 $u$ 邻域，$F_\nu'\ge c_\epsilon>0$。取实光滑内支窗 $\chi$，$\|\chi\|_2=1$。对 $u$ 的 Fourier 变量 $l$，有
$$
 \begin{aligned}
 \|\widehat{\chi U_{tf_\cdot}v}(l)\|
       &\le C_\chi\|v\|/(tc_\epsilon-l)
                                     &&(l<tc_\epsilon/2),\\
 \|\widehat{\chi U_{tg_\cdot}w}(l)\|
       &\le C_\chi\|w\|/l            &&(l>tc_\epsilon/2).
 \end{aligned}                                                       \tag{6}
$$
每个谱点按单调导数分部，分母的倒数有相应的全变差上盖；有折点时可先将凸相位局部磨光。积分谱测度即得。两个尾的平方积分均为 $O_{\epsilon,\chi}(t^{-1})$。$T$ 不随 $u$ 改变，故 Plancherel 给出平方权平均趋零。$w\perp P_J$ 时用相反的分界 $-tc_\epsilon/2$。两投影内在 $u=0$ 已是常数。依次用截断、任意小推进区间和 $t$ 极限得到 (5)。

最后，$T\in N'$ 只需在真空腿强逼近。先取 $w=Y\Omega$，$Y\in N$。$U_{tg}w$ 由 $U_{tg}Y U_{-tg}\in N$ 制备，算子范数至多 $\|Y\|$，故第二槽的替换误差至多 $\|Y\|\|(T-\widetilde T)\Omega\|$。$P_J w$ 由角区稿的条件期望有相同上盖。沿推进作小卷积即得上述范数连续的 $\widetilde T\in N'$，范数不增，再以 $N\Omega$ 的稠密性解除 $w$ 的限制。这个步骤不能把 $N'$ 换成任意有界算子。

## 只保留两腿的标准部分

仍取 $C\in M'$。对任意固定紧局域 $A,B$，(4) 左侧作为双线性形式，其任一子列可再取一列，使有限个稠密测试表上有极限。更直接，取一个自由超滤，在物理 Hilbert 超积中置
$$
            L(A\Omega\otimes B\Omega)
                      =[A\tau_{-ta}(B)\Omega] .
$$
因固定局域元类空对易和真空聚簇，$L$ 是从两份完整物理空间的张量积进超积的等距。它交织每个固定局域元在第一腿的作用和原列常作用，第二腿则对应逐列平移 $-ta$。令
$$
                     K=L^*[C_t]L .
$$
由两份精确从属，$K$ 与 $M\otimes1$ 及 $1\otimes M$ 对易。先对 $V_+$ 内紧局域元及其伴随用上述交织关系，再取双对易即可。因此
$$
             K(\Omega\otimes\Omega)\in E\mathcal H\otimes E\mathcal H .
                                                                    \tag{7}
$$
这一步允许 $C_t$ 在 $1-E$ 上任意作用。不能直接在两枚物理算子中间插入 $E$。

(4) 左侧的极限即 $K$ 的真空腿与 $A\Omega\otimes B\Omega$ 的配对。为识别 (7)，取 $A,B\in E M E$，在完整空间中作零延拓。虽未必紧局域，仍可用 (4)。确实用 $V_+$ 内菱形元作有界强星逼近，(4) 右边对 $A^*\Omega,B\Omega$ 的两项误差一致于 $t$，而测试张量也有普通范数收敛。故对这两腿，可用 (5) 算得配对为
$$
         \langle P_I A^*\Omega,C^* P_J B\Omega\rangle
            =\langle C\Omega,W(P_I A\Omega\otimes P_J B\Omega)\rangle .
$$
最后一步用保持真空的角区条件期望换 $A,B$，保持伴随，并用 $C|_E$ 与 $N$ 对易。由 (7) 及 $N\Omega$ 在 $E$ 中稠密，$K(\Omega\otimes\Omega)=W^* C\Omega$。此值不依赖超滤。放回任意固定的紧局域 $A,B$，再以 $M'\Omega$ 稠密于 $E$ 即得 (1)–(2)。

## 何时不损失范数

特别，$C\mapsto K$ 为从 $M'$ 到 $M'\bar\otimes M'$ 的保真空态的保幺完全正映射。$K$ 不依赖超滤，因为 $\Omega\otimes\Omega$ 对后一个代数分离。它等于先向两弧生成的子代数取条件期望，再按张量分解的限制作用提回完整空间。只需在真空腿和由 $M\otimes M$ 得到的稠密域上核验。于是
$$
   \|C\Omega\|^2-\|K(\Omega\otimes\Omega)\|^2
                       =\|(1-WW^*)C\Omega\|^2 .
$$
尚未证明此映射总能保留乘法。若一侧动量恰有非真空零壳，按两角稿 (2) 必损失对应部分。
