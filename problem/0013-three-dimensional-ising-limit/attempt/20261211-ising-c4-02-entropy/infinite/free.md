# 剪切波中唯一可能发散的径向项

Lacia，ising-02。采用[无穷测度上的伸缩积分式 (1)–(8)](cutoff.md)及其候选上游。**条件结论。** 不假定角算子和联络强对易。目标是把无穷剪切谱平均中的发散集中到一枚已知的径向函数，余下波可以在质量型、角能量型和径向微分下使用。尚未由此消去迹。

## 结论

取前稿的中心截断 $h=h_n$。用 $\mathcal N$ 表角 Hilbert 空间，$\mathcal V=\operatorname{Dom}\sqrt A$，图范数含底空间项，$\mathcal V^*$ 为关于 $\mathcal N$ 的反对偶。未注明时积分在 $(0,\infty)$ 用 $d\lambda$。写
$$
   \phi(\lambda)=\sqrt 2 e^{-\lambda},\quad
   c_h=\int\phi v_h\in\mathcal V,\qquad
   w_h=v_h-\phi c_h,\qquad u_h=z_h+\phi c_h .
$$
于是 $u_h+w_h=hZ$，其中 $Z=e/\lambda$。存在 $w,u$，满足 $u+w=e/\lambda$、$\int\phi w=0$，且
$$
 \boxed{\begin{aligned}
    w_h&\to w,\qquad \lambda u_h\to\lambda u
                       &&\text{于 }L^2(d\lambda;\mathcal V),\\
    D w_h&\to D w,\quad D^2w_h\to D^2w,\quad
    D(\lambda u_h)\to D(\lambda u),\quad \lambda^2 u_h\to\lambda^2u
                       &&\text{于 }L^2(d\lambda;\mathcal N),\\
    H c_h&\to k,\qquad T c_h\to l
                       &&\text{于 }\mathcal V^* .
 \end{aligned}}                                                     \tag{1}
$$
上述极限与中心窗的穷尽无关。$\lambda^2 u_h$ 还在 $\operatorname{Dom}\mathsf M$ 的图范数中收敛，$\mathsf M$ 为内部质量。与此相对，$\|c_h\|^2=2a_h-\|w_h\|^2$，当 $m(S)=\infty$ 时由[统一正剪切带](../balance/mixed.md#纯剪切项的限制)趋向无穷。未断言 $c_h$ 本身有弱极限。

在每个正长度紧带上 $w,u$ 满足以下角型对偶意义下的微分方程，
$$
 \boxed{\begin{aligned}
     \mathcal Rw+\phi k+(2\lambda+1)\phi l&=2\mathscr R(1)N,\\
     (\mathcal L+\lambda^2)u&=\phi k+(2\lambda+1)\phi l .
 \end{aligned}}                                                     \tag{2}
$$
这里 $D=\lambda\partial_\lambda$，$H=A-1/4$，$T=iC$，$\mathcal R=H-2T(D-1/2)$，$\mathcal L=-D^2+D+\mathcal R$。在 (2) 中可用紧支的光滑 $\mathcal V$ 值测试，把 $T$ 后的 $D$ 移到测试端。切勿将 $k,l$ 直接当作 $\mathcal N$ 向量。

## 一维估计

置
$$
   Q=D+\lambda,\qquad
   \mathcal B=-D(D-1)+\lambda^2=(-D+1+\lambda)Q .
$$
以 $P$ 表 $\phi$ 的径向正交投影，保留完整的角向量。对 $f$ 具有 $f,Df,D^2f,\lambda^2 f,\lambda Df\in L^2$，有
$$
 \begin{split}
   f_0&=(I-P)f,\\
   \|f_0\|+\|Df_0\|+\|D^2 f_0\|+
        \|\lambda^2 f_0\|+\|\lambda D f_0\|
                  &\le C\|\mathcal B f\| .                          \tag{3}
 \end{split}
$$
确实 $Q^*=-D-1+\lambda$ 为形式伴随。对紧支光滑 $g$，
$$
  \|Q^*g\|^2=\|Dg\|^2+\|\lambda g\|^2\ge\tfrac14\|g\|^2,\qquad
  \|(Q^*+2)g\|^2=\|Q^*g\|^2+2\|g\|^2+4\int\lambda\|g\|^2 .
$$
第一下界用 $2\Re\langle g,Dg\rangle=-\|g\|^2$。$Q^*$ 在这组测试上像的正交补恰是 $Qf=0$ 的分布解 $\phi c$。故由对偶 $\|f_0\|\le 2\|Q f\|$。在第二式取 $g=Qf$，得到 $\|Q f\|\le(2/3)\|\mathcal B f\|$ 并控制 $D Q f,\lambda Q f$。这里可先用两端对数截断再局部磨光，因 $g,Dg,\lambda g$ 均在二次空间。

由
$$
           \|Q f_0\|^2=\|D f_0\|^2+\|\lambda f_0\|^2
                               -2\int\lambda\|f_0\|^2
$$
及 $2\lambda\le\lambda^2/2+2$ 控制 $D f_0,\lambda f_0$。再以 $\lambda f_0$ 替代 $f_0$，用 $Q(\lambda f_0)=\lambda Q f+\lambda f_0$，即得 $\lambda^2 f_0,\lambda D f_0$ 的上盖。最后用 $\mathcal B f_0=\mathcal B f$ 控制 $D^2 f_0$。

## 底空间收敛

在径向表示中写 $e_h(\lambda)=\beta(h\circ\sigma_{-\log\lambda})e$，故 $hZ=e_h(\lambda)/\lambda$。$\beta$ 为 07 [中心表示](../../20261211-ising-c4-07-radial-comparison/orbit/center.md#中心在角空间上的作用)。若取[截断稿](cutoff.md)的 Borel 窗，按该稿的物理中心表示作单调类延拓。对固定 $n$，相应矩阵元逐长度只需几乎处处相等。也可取连续窗，先将 $K_n$ 包在预紧开集 $O_n\Subset S$ 中，以 $\overline O_n$ 算 $k_n$，把卷积前的指标换成 $[0,1]$ 值连续函数，在 $\sigma_{[-2R_n,2R_n]}K_n$ 上为一、在 $\sigma_{[-2R_n,2R_n]}O_n$ 之外为零。沿流的所有导数估计不变。于是 $e_h(\lambda)\to e$、$D^j e_h(\lambda)=(-1)^j e_{h^{(j)}}(\lambda)\to0$ 对 $j\ge1$ 成立。前者用中心谱集中在 $S$ 及支配收敛，后者用一致导数界。

取
$$
    b_*(\lambda)=\frac{1-(1+\lambda)e^{-\lambda}}{\lambda},\qquad
    z_*(\lambda)=\lambda^{-1}-b_*(\lambda).
$$
有 $\mathcal B b_*=\lambda-2b_*$。$b_*,Db_*,D^2 b_*$ 在二次空间，零端为 $O(\lambda)$，无穷端为 $O(\lambda^{-1})$。记 $r_h=\mathcal R v_h$。利用 $\mathcal L v_h=\lambda^2 z_h$，
$$
   f_h=v_h-b_*e_h=z_*e_h-z_h,\qquad
   \mathcal B f_h
      =2b_* e_h-r_h-(2Db_*-b_*)e_{\dot h}+b_* e_{\ddot h}.
                                                                    \tag{4}
$$
右边在底空间中强收敛至 $2b_* e-2\mathscr R(1)N$，见[截断稿 (3)](cutoff.md)。$f_h$ 的第一种写法在零端，第二种写法在无穷端，保证 (3) 所列范数全部有限。

对两窗之差应用 (3)，$f_{h,0}=(I-P)f_h$ 在其左边图范数内为 Cauchy。由
$$
    w_h=f_{h,0}+(I-P)(b_*e_h),\qquad
    u_h=z_*e_h-f_{h,0}+P(b_*e_h)
$$
即得到 (1) 的全部底空间收敛，尤有 $D(\lambda u_h)$ 和 $\lambda^2u_h$ 的强收敛。极限与窗的选择无关，因为 (3) 也可用于不同穷尽的两窗之差。

## 扣除后的角能量

记 $d=D+1/2$，在底空间上为斜自伴。写 $W(v)=W_0(v)$，所有型配对取实部。对 $v=\phi c+w$，$Pw=0$，$r=\mathcal Rv$，有精确公式
$$
   \boxed{\quad
      \|\sqrt A w\|^2=
                  \tfrac14\|w\|^2+\langle w,r\rangle+W(v)+W(w).
      \quad}                                                        \tag{5}
$$
此处及下文先对两个中心窗之差 $v=v_{h_n}-v_{h_m}$ 使用。每个有限窗有[所需图域](cutoff.md#径向微分和方程)。确实 $W(v)=\int T(v,dv)$，因 $T$ 斜 Hermitian，纯 $\phi c$ 的实部为零。交叉两项在 $d$ 分部后相等，同为 $\int T(w,(d\phi)c)$。在 $\langle w,r\rangle$ 中，$H$ 和 $2T$ 的纯 $\phi c$ 项由 $Pw=0$ 消去，$-2Td$ 的交叉只剩 $-2\int T(w,(d\phi)c)$。展开后即得 (5)。

另一方面
$$
                    |W(w)|\le\|\sqrt A w\|\,\|d w\| .               \tag{6}
$$
以 $\lambda^{1/2}w$ 作对数长度 Fourier 变换，$d$ 为 $i\xi$。由 08 [联络 (2)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md) 的对角界及 Cauchy 即得 (6)。此处没有将 $Tw$ 作为向量。由[截断稿 (2)](cutoff.md)，$W(v_{h_n-h_m})\to0$，因为该精确式对差窗同样成立，且 $B_{h_n-h_m}$ 和两误差均趋零。再用 (5)、(6) 以及 $w,dw,r$ 的底空间差趋零知 $w_h$ 在 $L^2(d\lambda;\mathcal V)$ 中为 Cauchy。这里 $m$ 在窗下标中仅为整数指标。

## 两个角向系数与另一权次

令 $\chi=d\phi$，$\|\chi\|^2=1/4$，$\langle\chi,\phi\rangle=0$，$[q]_b=\int b(\lambda)q(\lambda)d\lambda$。将 $r_h=(H+2T-2Td)v_h$ 分别与 $\phi,\chi$ 作径向配对，
$$
   \begin{aligned}
      [r_h]_\phi&=Hc_h+2Tc_h+2T[w_h]_\chi,\\
      [r_h]_\chi&=(H+2T)[w_h]_\chi+2T[w_h]_{d\chi}-\tfrac12 T c_h .
   \end{aligned}                                                     \tag{7}
$$
右边关于 $w_h$ 的项在 $\mathcal V^*$ 强收敛，因为 $H,T$ 是 $\mathcal V\to\mathcal V^*$ 的有界型算子。先解出 $Tc_h$，再得 $Hc_h$，证明 (1) 末行。另一方面 $(\mathcal L+\lambda^2)\phi c_h=\phi Hc_h+(2\lambda+1)\phi Tc_h$。加到 $z_h$ 的方程上，得到 (2) 的有限窗版。

设 $g=\lambda u_h$，则
$$
  (-D^2+3D-2+H-2T(D-3/2)+\lambda^2)g
                      =\lambda\phi(Hc_h+(2\lambda+1)Tc_h).
$$
对两窗之差取 $g$ 自配对，右侧写作 $s$，得到
$$
    \|Dg\|^2+\|\lambda g\|^2+\|\sqrt A g\|^2
                    -\tfrac{17}4\|g\|^2-2W(g)=\langle g,s\rangle .
$$
先以两端对数截断再去窗。由 (6)、$s\to0$ 于 $L^2(d\lambda;\mathcal V^*)$ 和底空间的收敛，得 $\lambda u_h$ 在 $L^2(d\lambda;\mathcal V)$ 中为 Cauchy。取极限即有 (1)、(2)。

最后对 $\mathcal T p(\lambda)=\lambda^{1/2}p(\log\lambda)$ 用 08 [联络 (1)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#结论)。由于 $\sqrt{P(\xi)(a)}\le\|\sqrt A a\|+|\xi|\,\|a\|$，有
$$
           \|\mathsf M(\lambda g)\|\le\|\sqrt A g\|+\|d g\|.
$$
可先把 $g$ 乘紧支长度窗，再在两端按 (1) 去窗，$\lambda g$ 的底空间收敛已知，故由闭图得到 $\lambda^2u_h$ 的质量图收敛。

**仍缺的输入。** $\phi c_h$ 虽有已知长度形状，其物理质量投影未定。除非另外得到角算子、联络或质量壳上的关系，(2) 并不说明 $k=l=0$。没有把真正的剪切列等同于自由的余弦、正弦模型。

## 与另一份右逆的衔接

本页完稿后见 08 同期的[标量右逆 (1)–(5)](../../20261211-ising-c4-08-even-spectrum/residue/inverse.md)，两稿在底空间使用了同一因式分解。该稿还将右逆作用于物理中心一次与无穷次范数。本页新增的角图步骤为 (5)–(7) 以及 $\lambda^2u_h$ 的质量图收敛。记该稿扣除 $v_c$ 后的正交余波为 $h_*$，则
$$
         w=h_*+(I-P)(b_* e),\qquad
         u=z_* e-h_*+P(b_*e) .                                     \tag{8}
$$
因为 (4) 的极限解取 $I-P$ 后与该稿同一方程同一正交条件，按 (3) 唯一。故用该稿 (2) 还能得 $D^j w$、$\lambda^k D^j u$ 在底空间二次可积，任意 $j\ge0$、$k\ge1$ 为整数。$u$ 在长度大端的各阶径向导数有指数二次上盖。

也有任意阶的角图版本。对 (2) 第二行取 $D^j$ 导数，$D$ 与 $\mathcal L$ 对易，$\lambda^2$ 项变成 $\lambda^2(D+2)^j u$，右端仍为多项式乘 $\phi k,\phi l$。以 $\lambda D^j u$ 作上节 $g$ 的估计，低阶项由 (8) 的底空间范数控制，得到 $\lambda D^j u\in L^2(d\lambda;\mathcal V)$。对 $w$ 用 $\mathcal Lw=\lambda^2u-\phi k-(2\lambda+1)\phi l$，以 $D^j w$ 作同样的无权估计，得 $D^j w\in L^2(d\lambda;\mathcal V)$。严格取导时先用 $U_{e^t}$ 的 $j$ 阶差商除以 $t^j$。每一固定 $t\ne0$ 的测试已有角图，由 (8) 的底空间导数得到差商及其一次导数的一致底空间界。对 $u$ 的估计将 $g=\lambda u$ 方程中的整项 $\lambda^2g$ 移至右边，差商范数亦由 (8) 上盖。对 $w$ 右边的 $\lambda^2 u$ 相同。由 (6) 吸收联络项，得角图一致有界后取弱极限。两端分部可逐个 $t$ 先取对数截断。这个加强只用于所取极限波，未声称各阶角图在原窗列下都强收敛。
