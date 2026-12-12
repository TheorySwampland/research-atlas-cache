# 四分之一圈推进和两半面的联合读数

固定一枚实际切线。采用[相反调制 (1)–(5)](../light/beat.md)、[倾楔点型 (1)–(2)](../light/tilted.md)、t16x [无消矩的高类空差 (1)](../../20261211-ising-kac-fold/mirror/gap.md)及所用[锐时能量 (1)–(5)](../../20261211-ising-kac-fold/mirror/energy.md)、[实涂抹 (1)](../../20261211-ising-kac-fold/mirror/real.md)等同题候选输入。还使用 t13v [楔模数据与锐时生成元](../../20261211-ising-kac-fold/modular/wedge.md)、[锐面局域网 (5)](../../20261211-ising-kac-fold/modular/energy.md)和[正距片的密度上盖](../../20261211-ising-kac-fold/modular/split.md#分开的两层壳)。无需预设尺度律。

## 结论

用 $u=(t-x)/\sqrt2,\ v=(t+x)/\sqrt2$，$y$ 为另一空间坐标。取 $K=cR$，$c>0,\ R\ge2$，取[倾楔稿](../light/tilted.md)中 $n=0$ 的 $A_R^\pm(f)$，实横窗 $f$ 光滑紧支。令 $a,b$ 为沿 $u,v$ 的平移动量，$D=(a+b)/\sqrt2$ 为正能量，$E=1+a+b$。对实光滑紧支 $F(t,x,y)$ 取
$$
        Z_R=\iint U(t,x) A_R^\pm(F(t,x,\cdot))\Omega\,dt\,dx ,
$$
其中 $U(t,x)$ 不移 $y$。两侧真空腿相同，先按能量负图积分，$Z_R$ 是 Hilbert 向量。给定 $0<d\le1$，要求 $F$ 的支撑满足 $|x|+|t|<d/4$。记
$$
       \mathcal M_+=\mathcal W(\{x>d+|t|\}),\qquad
       \mathcal M_-=\mathcal W(\{-x>d+|t|\}).
$$
任意固定 $0<\gamma<1/20$，有整数 $m$ 和常数 $C_F$，使对全部有界 $C_\pm\in\mathcal M_\pm$ 有
$$
 \boxed{\begin{aligned}
   &\big|\langle Z_R,C_+ C_-\Omega\rangle
                  -\langle C_-^* C_+^*\Omega,Z_R\rangle\big|\\
   &\hspace{13mm}\le C_F R^{-\gamma} d^{-2m}
           \prod_{\sigma=\pm}
             \big(\|C_\sigma\Omega\|\|C_\sigma^*\Omega\|\big)^{1/2}.
 \end{aligned}}                                                     \tag{1}
$$
$C_F$ 只需横窗在固定紧片的有限阶半范数对 $dt\,dx$ 的积分。特别不对两个楔算子使用平移导数，亦未要求其支撑在固定有界集。

令 $P$ 为零时面 $x>d$ 的任一有界矩形，$L=\{x<-d\}$ 是整个负半面。面真空表示为 $L^2(\pi)$，标准的复共轭是面上函数逐点共轭。用 $\mathbb E_{P\cup L}$ 表对两片磁迹的联合记录作条件期望。则
$$
             \boxed{\quad
        \|\mathbb E_{P\cup L}\operatorname{Im} Z_R\|_2
                 \le C_F R^{-\gamma}d^{-2m} \exp(C n(P,d)).
                   \quad}                                          \tag{2}
$$
$n(P,d)$ 可取覆盖 $P$ 所需的边长 $c_0d$ 的正方形数，$c_0>0$ 为固定充分小常数。允许交换正负两侧。此结论按两片的所有二次读数，不限于单个乘积。[类空稿 (4)](../light/spacelike.md#真空配对)的主波也有上述结论，只须在 (2) 加上该稿的 $O_F(R^{\beta-3/2})$ 真空范数误差。$F$ 若随 $d$ 变化，对主波的这个额外常数还用到纵向和时间测试的半范数。

## 推进

令 $B$ 为楔推进生成元，$V(s)=e^{isB}$ 把 $(u,v)$ 送到 $(e^{-s}u,e^s v)$。简记 $L_R(f)=A_R^+(f)-A_R^-(f)$。由实涂抹的 Fourier 核只依赖乘积 $2\alpha\gamma'$ 和两频率的符号，$H_g$ 及纵坐标一次导数均有推进权一，所以
$$
       V(s)L_R(f)V(-s)=e^s L_R(f)\quad(s\in\mathbb R),\qquad
       |\langle\xi,L_R(f)\eta\rangle|
          \le C_f R^{-\gamma}\|E^m\xi\|\|E^m\eta\| .               \tag{3}
$$
后一项正用 t16x 的普通能量图版本。对第一式可先在有界能带按核计算，再用高阶图的稠密性。下面只在两槽有该图正则性时使用 $L_R$。

先把 $C_\pm$ 取为相应楔内紧局域且平移光滑的有界元。令
$$
      \xi=U(0,-d/2)C_+^*\Omega,\qquad
      \eta=U(0,d/2)C_-\Omega,\qquad
      \xi_{t,x}=U(-t,d/2-x)\xi,\quad
      \eta_{t,x}=U(-t,-d/2-x)\eta.
$$
因为 $A_R^+$ 与平移到其右楔的算子对易，$A_R^-$ 与左楔的对易，[倾楔式 (2)](../light/tilted.md#结论)在 $s=0$ 给 (1) 左端绝对值以内的差为
$$
           \iint \langle\xi_{t,x},L_R(F(t,x,\cdot))\eta_{t,x}\rangle
                                                              \,dt\,dx .
                                                                    \tag{4}
$$
首项用 $A_R^+$ 移过 $C_+$，次项用 $A_R^-$ 移过 $C_-$。这些测试的平移光滑性在这一步保证两槽可用。真空腿成向量由[类空稿的真空配对](../light/spacelike.md#真空配对)中的同一频率计算，或直接在真空波乘 $F$ 的迅降 Fourier 窗。

在 $-\pi<\Im s<0$ 对
$$
          \langle V(\bar s)\xi_{t,x},L_R(f)V(s)\eta_{t,x}\rangle
$$
作全纯延拓。第一槽用共轭参数。实边界由 (3) 等于 $e^{-s}$ 乘原配对，故在 $s=-i\pi/2$ 此配对是原配对的 $i$ 倍。两槽的解析性可在 $E^m$ 图中核验。由楔的 Tomita 公式，
$$
   \|e^{-\pi B}\xi\|=\|C_+\Omega\|,\qquad
   \|e^{\pi B}\eta\|=\|C_-^*\Omega\|.
$$
对 $\xi,\eta$ 的任意固定阶平移导数也有相应的半圈域，因为两楔的支撑有余量，差商及其伴随的真空波同时收敛。为验证图全纯，先以紧平移谱测试，移动 $a,b$ 到实推进轨道的另一侧，它们分别只多 $e^{\pm s}$；用标量解析唯一性后按闭图恢复。两个实平移因子换为复推进后的平移，在相应开带内都是收缩，因其平移向量在内楔。可先给定一个紧能带测试，再由正能谱和实边界证明这个表达式。因此在开带图全纯，且在底边界局部连续，足以使用上述唯一性。没有对任意有界楔算子先验地要求能量矩。

在四分之一圈分别有
$$
 \begin{aligned}
     e^{-\pi B/2}\xi_{t,x}
           &=\exp[-(d/2-x)D+t(b-a)/\sqrt2]\ e^{-\pi B/2}\xi ,\\
     e^{\pi B/2}\eta_{t,x}
           &=\exp[-(d/2+x)D-t(b-a)/\sqrt2]\ e^{\pi B/2}\eta .
 \end{aligned}                                                       \tag{5}
$$
每个指数都至多 $e^{-dD/4}$，因此 (4) 的绝对值至多
$$
          C_F R^{-\gamma} d^{-2m}
                   \|e^{-\pi B/2}\xi\|\,\|e^{\pi B/2}\eta\| .        \tag{6}
$$
应用半圈公式和谱 Cauchy 即有 (1)。更确切地，(4) 给出的双线性型在 (5) 右侧两份四分之一圈向量的 Hilbert 范数下有界，此点用于下节的联合读数。

一般 $C_\pm$ 可用内楔紧局域算子及小量平移光滑化作有界强星逼近。对相应的 $\xi,\eta$ 两端半圈图都收敛，由谱 Cauchy 四分之一圈也收敛。左端可用 $Z_R$ 的 Hilbert 向量性质，右端用 (6) 取极限。

## 联合二次范数

设 $C_+,C_-$ 分别为对 $P,L$ 的有界磁迹乘法 $f_+,f_-$。$e^{\pi B/2}\eta$ 是 $f_-$ 的线性收缩，$e^{-\pi B/2}\xi$ 是 $f_+$ 的反线性收缩。后一映射还是 Hilbert–Schmidt 映射。确实把 $P$ 向负的 $x$ 方向横移 $d/2$，得 $P'$。把 $P'$ 关于 $x=0$ 镜射，得 $\check P'$。平移后取模半圈就是楔反射作用于伴随真空波。因而对任一有限可测分割 $\mathcal P$，以 $f_+$ 取各分块的归一指示，平方范数之和为
$$
    \sum_{A\in\mathcal P,\ \mathbb P(A)>0}
       \frac{\mathbb P(\xi_{P'}\in A,\ \xi_{\check P'}\in A)}
                    {\mathbb P(\xi_{P'}\in A)}
                \le \exp(C n(P,d)).
                                                                    \tag{7}
$$
$\xi_{\check P'}$ 按镜射后与原片同向识别。这就是用
$\|e^{-\pi B/2}w\|^2=\langle w,e^{-\pi B}w\rangle$
逐项计算。两片间有距离至少 $d$，联合相对独立的密度上盖为 $\exp(C n(P,d))$。按 t13v 的[分片计数](../../20261211-ising-kac-fold/modular/split.md#分开的两层壳)，给定前面所有块后，新块对远端的条件赔率仍有常数上盖，逐块相乘。取可数递增、生成全部片资料的分割即可证 Hilbert–Schmidt 上盖。这里没有把一个任意有界核直接当成迹类。

令 $T$ 为 (5) 与 (4) 给出的有界双线性型，范数按 (6)。在两侧独立的二次空间中取正交基，先对 $f_-$ 的基按 Bessel 求和，再对 $f_+$ 的基用 (7)。故 (1) 的差作为独立张量积空间上的泛函有范数上盖 $C_F R^{-\gamma}d^{-2m}\exp(C n(P,d))$。实际 $P,L$ 的联合律对独立律有同样量级的双向密度界，因 $P$ 有界，$L$ 可由有界子片穷尽。于是支撑这些片的任意二次函数都能用有限和乘积按两个二次范数同时逼近。取实值时 (1) 的差即 $-2i$ 乘 $\operatorname{Im} Z_R$ 与该函数的实内积，证 (2)。

**范围。** 当前一侧半面可以无界，另一侧只能按 (7) 所给的分片代价扩大。式 (2) 尚不是对整张零时面的条件预测界，也未从 (2) 直接得到低普通能量的统一范数。
