# 只付法向正热时的远横环幂界

Lacia，ising-max-02。用[两侧实边 (1)–(5)](shift.md)（65ac2524）和 03 [远环 (3)][far]、[单腿 (2)–(5)][drift]、[整轴 (2)–(5)][beyond]（Git blob abcdaaa4f76f、7fdbfaba2f66、27d757ab19fd）及其候选输入。03 已在空环分腿后得到可和的尾界。这里将 Gevrey 逼近改成随 $r$ 变化的紧支滤波，保任意指定正热时，在所有局域列的单位球上给出固定幂。下文仍取 $a$ 是 $u$ 的正动量，$G_r=H_{r^2g_0(y/r)}$，$0\le g_0\in C_c^\infty$，支于 $1/2\le|y|\le4$。

## 结论

$B$ 为单位菱形中的收缩，允许为有任意旁腿重数的列算子，定位按每一分量。$x=B\Omega$。任取紧集 $K\subset\{\Re z>0\}$。存在 $\epsilon>0$，$C<\infty$，使
$$
  \boxed{\quad
      \sup_{z\in K}\|
         (1-e^{-H_{y^2\mathbf1_{|y|>R}}})^{1/2} e^{-za}x\|
                                         \le C R^{-\epsilon}
                         \qquad(R\ge2).
     \quad}                                                        \tag{1}
$$
常数可依赖 $K$，对所有实际切线和收缩共同。$b$ 任意大。余荷由位置测量的非负积分定义。特别地，在 $e^{-za}x$ 上把 $e^{icH_{y^2}}$ 换成 $e^{ic H_{y^2\gamma(y/R)}}$ 的普通误差满足同一界，$\gamma\in[0,1]$ 在 $[-1,1]$ 等于一，$c$ 在固定有界集。由全体剖面强对易及 $|e^{ic\lambda}-1|^2\le C_c(1-e^{-\lambda})$ 即得。这里没有将截断后的酉宣称为局域元。

## 保留低频的平台

有实偶函数 $m_n$，为固定紧支光滑时间窗的 Fourier 变换，$n\ge1$，满足
$$
 \begin{gathered}
    0\le m_n\le1,\qquad
    \sup_{|a|\le n}|1-m_n(a)|+\sup_{|a|\ge4n}|m_n(a)|
                                             \le C e^{-c n},\\
       \|(\check m_n)^{(j)}\|_1\le C_j(1+n)^j
                             \qquad(j\text{ 任意固定}).
 \end{gathered}                                                     \tag{2}
$$
具体取固定光滑偶概率核 $\phi$，紧支于很小的原点邻域，令 $p_n(s)=c_n|\widehat\phi(s/n)|^{2n}$，选 $c_n$ 使积分一。$|\widehat\phi|$ 在零外严格小于一，且 $c_n\lesssim1$ 由 $|s|\le1$ 的下盖。故 $|s|>n$ 的质量指数小，可留下两个因子作积分。以 $p_n$ 卷积 $0\le\chi(s/n)\le1$，$\chi$ 偶、$[-2,2]$ 上为一、支在 $[-3,3]$，得 $m_n$。逆变换支撑由 $2n$ 份半径 $O(1/n)$ 的卷积给出。阶 $j$ 的一次范数上界用 $\int |s|^j p_n(s)\,ds\lesssim_j n^j$ 和 $\check\chi$ 的各阶导数一次范数即得。

令 $h=1/r,\ n=\lfloor\lambda\log r\rfloor$，$\lambda>0$ 是后定的小常数。取 $x_n=m_n(a)x$。它由 $B$ 沿 $u$ 作共轭卷积而得，列仍在固定菱形，范数一致，固定阶 $u$ 导数至多为 $\log r$ 的固定幂。可先沿 $v$ 任意窄地平滑再在每条切线上撤去，因为以下全部一致估计不读该方向的导数。固定倍菱形对实边稿的影响只在所需 $r$ 下端及 $|t|$ 下端，亦可先作固定倍单位换算。

## 第一次半面与单腿的幂

写 $G=G_r,\ J_h=1-e^{-hG}$，$U_s=e^{isG}$。取实边稿的 Fourier 乘子在正轴等于 $e^{-\lambda'/2}$，负轴光滑快降延拓。把实边稿 (1) 用于
$$
   F(z)=\langle e^{i\bar z a}x_n,J_h e^{-iz a}x_n\rangle,\qquad
                                                 \Im z<0 .
$$
这是有一致常数上盖的全纯函数。两侧的某个固定正长段上界为 $C h(1+\log r)^m$，因为实边稿的常数在固定几何下对列的范数和 $u$ 一阶导数只用平方。用两常数于 $-i$，存在不依赖 $\lambda\le1$ 的 $\theta>0$，
$$
                  \|J_h^{1/2}e^{-a}x_n\|\le C r^{-\theta}.
$$
按 03 单腿稿 (5) 前的链式，
$\Gamma_a(J_h)\le C h$。于是 $v=e^{-a}x_n$ 满足
$$
          \|J_h^{1/2}e^{ita}v\|\le C(r^{-\theta}+|t|^{1/2}r^{-1/4}),
$$
因为 $\|\sqrt a\,v\|$ 有共同上盖。取 $M_n(s)=e^s \chi_1(s/n)$，$\chi_1$ 光滑紧支，等于一于 $[0,4]$，支在 $[-6,6]$。其 Fourier 核带权 $1+\sqrt{|t|}$ 的一次范数至多 $C e^{7n}$，可用两次分部。$M_n(a)v$ 距 $x_n$ 至多 $C e^{-cn}$，由 (2)。固定 $7\lambda<\tfrac12\min(\theta,1/4)$，积分上式给出
$$
            \|J_h^{1/2}x_n\|\le C r^{-\theta_1},\qquad\theta_1>0.
$$
再用链式，$\|\sqrt a\,x_n\|\lesssim1+n$，所以有固定 $\theta_2>0$ 使
$$
       \|(U_s-1)e^{ita}x_n\|
           \le C(1+|s|/h)(1+|t|) r^{-\theta_2}
                                      \qquad(s,t\in\mathbb R).       \tag{3}
$$
这里用 $|e^{is\lambda'}-1|^2\le C(1+|s|/h)^2(1-e^{-h\lambda'})$。出现的全部对数幂都可在取严格小幂时吸收。

## 第二次半面

实边稿 (4) 在 $0<l\le h$ 的导数积分中用 (3) 和该稿 (5)。把半线真空腿截在 $a\le N,\ b''\le B_0$，$b''=r^2 b$。按该稿 (3)、(5) 前的余幂以及核的固定阶矩，取 $B_0=r^{1/2},\ N=r^\nu$，在 $t_1\le |t|\le r^\kappa$ 上，导数与撤去共轭后的差至多
$$
     C(1+\log r)^m(1+|t|)^m
            \left(N^{-1/8}+r^{-1/4}
                  +(1+N)^{3/8}(r^{-1/2}+r^{-\theta_2})\right) .
$$
这里先取 $\kappa<1/4$ 以支付 $b''$ 截断，$t_1$ 固定充分大。撤去共轭后两项有同一核积分系数，由 03 远环稿 (3) 给 $C(1+\log r)^m r^{-\eta}$。该证明只用固定阶的 $u$ 导数，且均多项式进入，缩小 $\kappa$ 不影响使用。先取 $\nu>0$ 充分小，再缩小 $\kappa>0$。实边稿末段截核的误差可取任意次数，积分得一致
$$
                     |F(t)|\le C h r^{-\theta_3},\qquad\theta_3>0
                         \quad(t_1\le|t|\le r^\kappa).              \tag{4}
$$
取固定 $T$ 充分大。对 $T\le u\le2T$，从 $-iu$ 看 (4) 两段以外的调和测度至多 $C(t_1/T+T/r^\kappa)$。两常数得 $F(-iu)\le C r^{-1-\theta_3/2}$。以 $1-e^{-G}\le h^{-1}J_h$ 及 $\|e^{-ua}(x_n-x)\|\lesssim e^{-c' n}$，得某个 $\theta_4>0$，
$$
            \|(1-e^{-G})^{1/2}e^{-ua}x\|\le C r^{-\theta_4}
                                      \quad(T\le u\le 2T).
$$
最后对向量 $(1-e^{-G})^{1/2}e^{-za}x$ 在右半面删去 $[T,2T]$ 再用两常数。该段的调和测度在任意指定内紧集上有正下界，故得到逐环固定幂。可取 $T$ 大于 $K$ 的模上界。使 $g_0$ 在 $1\le|y|\le2$ 上盖住 $y^2$，用 $1-e^{-\sum G_j}\le\sum(1-e^{-G_j})$ 和二幂求和得到 (1)。证毕。

[far]: ../../20261211-ising-c4-03-even-channel/cone/farpower.md
[drift]: ../../20261211-ising-c4-03-even-channel/cone/drift.md
[beyond]: ../../20261211-ising-c4-03-even-channel/cone/beyond.md
