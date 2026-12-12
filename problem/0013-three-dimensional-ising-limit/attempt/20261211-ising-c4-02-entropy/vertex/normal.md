# 中心乘积的光面位移和严格转移的次序

Lacia，ising-max-02。采用[中心乘积 (1)–(4)](product.md)、[交换子 (1)–(5)](central.md)、t16w [点型 (1)–(3)][point]及[负转移 (1)、(5)][negative]的模型与候选前提。$\nu=\beta-\alpha/2<1/2$，$\gamma=3/2-2\beta>0$。$\mathcal E_t$ 是 $(1+a+b)^t$ 图。两端及测试的纵动量带均固定有界。

## 中间动量窗

令 $K_Q=\rho(a/Q^2)$，其中 $\rho$ 实光滑紧支，零附近为一。则中心乘积也可由
$$
             \mathcal B(T_1,T_2)
                      =\lim_{Q\to\infty}
                        \mathring{T_1 K_Q T_2}                       \tag{1}
$$
在两份 $\mathcal E_t$ 图上读取，$\nu<t<1/2$。在任一固定能带，先在原转移截断中取右窗 $\rho$，左窗取大一固定倍的光滑平台，在所用中间动量上恒一。把 $\rho((a_{\rm mid}-a_{\rm in})/Q^2)$ 换成 $\rho(a_{\rm mid}/Q^2)$，误差按外端和 (2) 的两枚单场上盖为 $O_{A,B,\epsilon}(Q^{-2+2\nu+\epsilon})$，因为可以在两个 $a$ 段之间用 Fourier 一次范数估计平移差。这里 (2) 指[中心乘积稿的单场界](product.md#两端图)。真空数无误差。为取图极限，还需 $P_{A,B}$ 上的共同 $O(A^{\nu+\epsilon})$ 上盖。$Q\lesssim\sqrt A$ 时用单场上盖。其余 $Q$ 从 $C\sqrt A$ 以二幂递增，每一段中间窗差支在 $a_{\rm mid}\sim Q^2$，可将两份转移各乘相应的光滑平台。对该差仍先换为右转移差窗，误差 $O(A Q^{-2+2\nu+\epsilon})$，可和且总计至多 $O(A^{\nu+\epsilon})$。余项按[中心乘积 (1)](product.md)首行证明求和。由此得 (1)。

## 完整共轭

对实光滑有界剖面 $g$，各阶导数有界，令 $V_g=\exp(iH_g)$，$H_g=b\,p(g(Y+x))$。记 $T_i^g$ 为原测试在横点 $y$ 的光向转移窗乘 $e^{i\lambda g(y)}$，$\lambda$ 是有号转移。则
$$
       \boxed{\qquad
              V_g\mathcal B(T_1,T_2)V_g^*
                          =\mathcal B(T_1^g,T_2^g).
              \qquad}                                              \tag{2}
$$
按上述图的配对读取。特别对两份独立的纵坐标有精确的局部平移，横测试可以重叠。

先在 $b$ 的固定上端下看 $[V_g,K_Q]$。质量二次型给
$$
 \|[a,V_g]\|_{\rm form}(u,v)
       :=|\langle u,[a,V_g]v\rangle|
       \le C_{B,g}\big(\|u\|\|\sqrt{1+a}\,v\|
                             +\|\sqrt{1+a}\,u\|\|v\|\big).
$$
具体采用[速度平方](../review/local.md)对 $e^{isH_g}a e^{-isH_g}$ 的型多项式，一阶系数的对角由正性压在 $C\|u\|\|\sqrt a\,u\|$。极化时先将两槽以相反正倍数放缩，或用
$C(\tau\|\sqrt a\,u\|^2+\tau^{-1}\|u\|^2)$ 再优化 $\tau$；后一法取 $\tau$ 使两份交叉项上界之和最小。二阶项有界，$V_g$ 保半阶图，得式。对 $\rho(a/Q^2)$ 用几乎解析延拓的预解积分，得
$$
              \|[V_g,K_Q]\|\le C_{B,g,\rho}/Q .
$$
确实 $z$ 在固定紧盒，两枚 $(z-a/Q^2)^{-1}$ 各至多 $|\Im z|^{-1}$，其中一枚加 $\sqrt{1+a}$ 至多 $C Q/|\Im z|$，还有 $Q^{-2}$。用二阶以上延拓使 $\bar\partial$ 至少二阶消失即可，公式也可由对标量 Cauchy 积分分部再取谱积分得到。

在 $a$ 的中间二幂频率 $M,N$ 上（此段以 $\sqrt{1+a}\sim M,N$ 为记号），$M,N\le C Q$ 两边合成一带，以上对易子及两枚单场图上盖合付 $O(Q^{-1+2\nu+\epsilon})$。一带 $M\gg Q$ 时另一带必须 $\lesssim Q$，否则 $K_Q$ 归零。这两个带间的 $V_g$ 至多 $C/M$，用另一枚 $\rho_0(a/M^2)$ 在小带恒一、大带恒零的对易子即可。因 $\nu<1/2$，与两份单场的至多 $C M^{\nu+\epsilon/2}$ 相乘仍有可和的严格负幂。这里先用固定能带外槽，若保留外端 $V_g^*$，它将能带送入半阶图。相同估计仍成立，因为 $T_i$ 的单场界在一端为半阶图时可在该端的高带绝对求和。

用[磁点共轭 (1)][point]在 (1) 中把两份 $T_i$ 共轭。中间多出的 $V_g K_Q V_g^*-K_Q$ 正是上述误差，右端的一枚 $V_g^*$ 可与 $T_2^g$ 合成 $T_2 V_g^*$。在有界中间带上的移槽可先作，再去掉中间两端的辅助截止；上述估计给尾收敛。由于 $V_g\Omega=\Omega$，减去的真空常数也只差同一误差。最后用图收敛及 $V_g$ 保图即证 (2)。

## 一正一负

若 $A_f,A_j$ 均为纵转移紧含负半轴的裸场，则
$$
     \boxed{\quad
       \mathcal B(A_f^*,A_j)=\mathcal B(A_j,A_f^*)=A_f^* A_j
                            \quad\text{按型}.
       \quad}                                                      \tag{3}
$$
事实上 (1) 第一种次序在右端和左端分别作用普通的负转移窗，两端按[负转移 (5)][negative]从 $\mathcal E_t$ 映到普通空间，真空常数为零。$K_Q$ 强趋于一，另一种次序用对称性。第二种次序中的单个 $A_f^*$ 并不必在测试态上成为普通向量。

在固定能带上还有绝对误差式
$$
 \begin{split}
   \langle A_{j,Q}^*\xi,A_{f,Q}^*\psi\rangle
         -\langle A_{j,Q}^*\Omega,A_{f,Q}^*\Omega\rangle
                                               \langle\xi,\psi\rangle
       =\langle A_f\xi,A_j\psi\rangle
                           +O_{\epsilon}(Q^{-\gamma+\epsilon})
                                            \|\xi\|\|\psi\| ,
 \end{split}                                                       \tag{4}
$$
$A_{i,Q}$ 为中心乘积稿的紧转移截止，常数依赖能带和固定支撑，允许两个横向调制任意。直接应用中心乘积 (1) 和 (3)。这给真空发散扣除后完整的有限部分。它对同窗和同态非负，只等于对应降频波的平方范数。并未把整个实时间多点律断为 Gaussian。

[point]: ../../20261211-conformal-locality/shellflux/point.md
[negative]: ../../20261211-conformal-locality/marginal/negative.md
