# 沿光向的低能带多出严格幂

Lacia，ising-max-02。采用[矩形 (1)–(3)](rectangle.md)、[真空细带 (1)](massline.md)、f871b8f9 [平方根界 (5)](concentration.md)及各自候选前提。任一题定实际切线。$A$ 为任一固定半径菱形内的翻号偶元。$H=(a+b)/\sqrt2,\ 2ab=M^2+k^2$。

## 结论

对固定 $C$，$L\ge2$，写 $P_L=\mathbf1_{\{a\le C/L^2,\ b\le C\}}$。存在 $\kappa>0$，使
$$
 \boxed{\quad
       \|P_L(A-\omega(A))P_L\|
                 \le C' L^{-1/2-\kappa}\|A\| .
       \quad}                                                      \tag{1}
$$
不额外截横动量。普通能带的窄窗法直接给 $L^{-1/2}$；额外幂使用了两轴之一的低能、偶真空质量的低端以及严格的 $\alpha>1/2$。$\kappa$ 可对所有实际切线统一。证明用固定的保守参数，不追最优幂。

## 先分两种转移

去掉真空，$\|A\|\le1$，可先取自伴。取
$$
       R=L^{1/10},\qquad l=L^{1/20},\qquad e=L^{-1/1000}.
$$
在 $P_L$ 上 $|k|\le C_1/L$。将 $b$ 转移以 $\tau(\gamma/e)$ 截到零附近，$\tau$ 实偶光滑，在 $[-1,1]$ 为一，支于 $[-2,2]$。由[矩形 (3)](rectangle.md)，这一块为
$$
                          O(L^{-1/2} e^{2\alpha-1}).                 \tag{2}
$$
这里 $e$ 是小量，$e^{2\alpha-1}$ 指其幂。其余只需做降 $b$ 的一块，取窗 $\zeta_e$ 等于 $1-\tau(\gamma/e)$ 在 $[-C,0]$ 的值，支在 $[-C-2,-e]$，例如乘固定外截断。它的逆 Fourier 一次范数至多 $C(1+|\log e|)$，远尾在长度 $T\ge1/e$ 外至多 $C_N(eT)^{-N}$。这可按负半轴二幂片分割，用单位光滑上盖及几何级数。

选 $\rho$ 实偶光滑紧支，零邻域平台一；$f$ Schwartz，其 Fourier 变换紧支，在 $[-2C_1,2C_1]$ 为一。定义
$$
  B=\rho(l\operatorname{ad}_a)\zeta_e(\operatorname{ad}_b)A,\qquad
  Z=L^{-1/2}\int f(x/L) B(x)\,dx ,
$$
$x$ 指沿 $k$ 方向作空间平移。对充分大的 $L$ 有
$$
          P_L\zeta_e(\operatorname{ad}_b)A P_L=L^{-1/2}P_L Z P_L .
                                                                    \tag{3}
$$
这是两端平移谱上的平台。可用弱算子积分，$B$ 的范数至多 $C(1+|\log e|)$，无平滑生成元前提。

## 两份小量

第一份是伴随真空波。$Z\Omega=0$，而 $Z^*\Omega$ 只读
$$
        0\le a\lesssim1/l,\qquad e\le b\le C+2,\qquad
                    |k|\lesssim1/L,\qquad M\lesssim l^{-1/2}.
$$
在 $A^*\Omega$ 上所乘符号至多 $C\sqrt L$。故由[真空细带 (1)](massline.md)取 $s=1/4$，
$$
                     \|Z^*\Omega\|^2
                          \lesssim l^{-1/4} e^{-3/4}.               \tag{4}
$$

第二份是交换子的非真空部分。对固定能带 $P_E$，
$$
 \|P_E([Z,Z^*]-\omega([Z,Z^*]))P_E\|
                  \lesssim_E R^2 L^{-1/2}(1+\log L)^2+O_N(L^{-N}).
                                                                    \tag{5}
$$
把 $B$ 沿两轴的积分都光滑截到平移长 $R$ 内，代价在普通算子范数上为任意次 $L$ 快降，因为 $R/l,eR$ 都有固定正幂增长。虽然 $Z$ 的粗范数含 $\sqrt L$，代价仍可略。截后的交换子在 $|x-y|>C_2R$ 时严格为零，余段是半径 $C_3 R$ 内的翻号偶元，范数至多 $C(1+\log L)^2$。按[平方根界 (5)](concentration.md)在能带内宽 $1/L$ 的任意两 $k$ 格子之间，去真空值后范数至多 $C_E R L^{-1/2}(1+\log L)^2$。积分付 $O(R)$，因为固定间距时 $L^{-1}\int |f(x/L)f((x+t)/L)|dx$ 有共同上盖。两个窗的 $k$ 转移都不超过 $C_f/L$，合块每行列只需固定项数，证 (5)。平移截断只在两轴，未截 $x$ 的核。

## 沿纵频递推

$Z$ 使 $b$ 至少降低 $e$，$a$ 两向传递至多 $C_\rho/l$。从 $P_L$ 出发取至多 $1+C/e$ 步，所有输出都在固定普通能带，因为 $1/(le)$ 有界。令 $P_j'$ 为 $b\le C-je,\ a\le C/L^2+j C_\rho/l$ 的投影，$P_0'=P_L$。由 $ZP_j'=P_{j+1}'ZP_j'$，
$$
 \begin{aligned}
       \|ZP_j'\|^2
          &\le\|Z^* P_{j+1}'\|^2\\
          &\le \|ZP_{j+1}'\|^2+
                       \|Z^*\Omega\|^2+
                    C_E R^2 L^{-1/2}(1+\log L)^2+O_N(L^{-N}).
 \end{aligned}
$$
末端的投影为零。相加得
$$
       \|Z P_L\|^2
          \lesssim l^{-1/4} e^{-7/4}
                   + e^{-1} R^2 L^{-1/2}(1+\log L)^2
                       \lesssim L^{-1/100}.
$$
因 $1/80-7/4000>1/100$，第一项亦足。由 (2)–(3) 得 (1)，例如可取 $\kappa=(2\alpha-1)/1000$。证明没有把质量趋零的整个输入带误当成真空。
