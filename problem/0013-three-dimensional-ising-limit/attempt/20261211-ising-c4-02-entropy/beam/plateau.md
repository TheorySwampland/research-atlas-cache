# 质心平台和不增长的纵余量

Lacia，ising-max-02。取题定三维最近邻、单位耦合、零场、精确临界、无限自由态 Ising 的任意一条实际磁切线 $X$。采用 03 [固定母波 (1)–(3)][trace]（fbc2e135）、[真空腿 (1)–(5)][leg]（c931adaf）、[滤波 (4)][reach]及各自的候选前提。这里给出逐中心版制备，仍使用固定 $X$ 的同一个 $S_e=J_\ell[H(eM)]$。本页的 $p$ 表包含质心的概率，另以 $p_0$ 表代价指数。

## 只看平台

$c=(c_1,c_2)$ 在紧盒 $\mathcal C$，$c_2-c_1$ 有严格正下界。$d_2\in[0,1]$ 在两个端窗的邻域依次为零、一。写
$$
 \tau=p(d_2),\quad \bar Y_c=c_1+(c_2-c_1)\tau,\quad
 U_c=p\left(\min_j |y-c_j|^2\right),\quad V_c=bU_c .
$$
$v$ 的动量 $b$ 在固定正紧带，$\psi\in C^\infty_c(0,1)$。缩小盒并细分份额窗，可取 $f\in C^\infty_c$ 支在两端窗间隙，$\tau\in\operatorname{supp}\psi$ 时 $f$ 在所有 $\bar Y_c$ 的固定邻域恒一。取
$$
 x=F(b)\psi(\tau) f(Y) S_e,\qquad R=1/h,\qquad
 z_{h,c}=s^{-1}e^{-R^2 V_c/2}x .
$$
$F$ 光滑正紧支。以下取
$2\beta<p_0<3/2,\ s^{-1}\le C R^{p_0}$。假定沿所考察列有某个固定 $q$ 和共同常数使
$$
           \|\mathbf1_{V_c\le t^2h^2}x\|\le C s t^q\quad(t\ge1).
                                                                    \tag{1}
$$
可令 $p_0$ 略大于 $q$，接 03 时如此选取。

在 $Y=p(y)$ 的外纤维上，
$$
              |Y-\bar Y_c|\le C\sqrt{U_c}.                           \tag{2}
$$
事实上 $y-c_1-(c_2-c_1)d_2(y)$ 绝对值逐点至多常数乘到两个中心的较短距离。故在指定份额及 $U_c\le u_0$ 内原 $f$ 恒一，且 $\Lambda^2=p((y-Y)^2)$ 有共同正下界。$u_0>0$ 固定，取 $e$ 使真空腿稿大质量论证可用。

## 结论

在 $X_h=\sigma_{\log h}X$ 的短单位下，任取 $2p_0/3<\nu<1$，有
$$
 \boxed{\begin{aligned}
  B_{\pm,h,c}&\in\mathcal M_{X_h}\{\pm u<0,\ \pm v>-\ell_h\},
          &\ell_h&=o(R^\nu),\\
 \|B_{\pm,h,c}\|&=o(R^{3\nu/2}),
          &\|B_{\pm,h,c}\Omega-z_{h,c}\|&=o(1) .
 \end{aligned}}                                                       \tag{3}
$$
右下角按换单位像读。无需排除任何中心。更准确地，任给 $\epsilon>0$ 可令 $\ell_h\le R^\epsilon$，$\|B_{\pm,h,c}\|\le s^{-1}R^\epsilon$。两楔的算子可不同。

## 逐片重置横窗

沿用真空腿稿的 $A,D$。取 $\delta$ 为 $R^{-\alpha}$ 邻近二幂，$\alpha>0$ 待选。$L$ 为 $R^m$ 邻近二幂，$m>2p_0$ 固定。原 $F(b)f(Y)S_e$ 换作
$$
       F(b)\sum_{\delta\le l<L} f_l(Y) J_\ell
                [A(l^2M^2)-A(4l^2M^2)],\qquad l\in2^{\mathbb Z},
                                                                    \tag{4}
$$
其中 $l<1$ 时 $f_l=f$，$l\ge1$ 时 $f_l(Y)=f_0(Y/l)$，$f_0$ 是固定光滑紧窗，在含所有上述小 $U_c$ 下 $Y$ 的大对称区间内恒一。这里的 $f_0$ 只作低质量横窗。

在小 $U_c$ 与 $\psi$ 支撑的交上，各片横窗都等于一，故逐点恢复原望远镜和。归一前大质量误差 $O_N(\delta^N)$ 由真空腿稿 (2) 后的长度支撑给出。小质量误差 $\le C L^{-1/2}$ 直接由 $\rho_0([0,t])\le Ct$ 和 $A$ 快降给出，这里 $Y$ 在固定紧段。其余区域上每个 $l\ge1$ 的整片普通范数至多
$C\|f_l\|_2 l^{-1/2}\le C$，小 $l$ 的和至多 $C\delta^{-1/2}$。所以乘 $\psi$ 及该端滤波稿的 $f_n(R^2 V_c)$ 后，$U_c>u_0$ 部分归一误差对固定充分大 $n$ 为 $o(1)$。再由 (1) 与 $f_n$ 的统一多项式尾，原 $x$ 上可令 $n$ 充分慢地增大，滤波逼近指数。第一步小质量只用了固定 $Y$ 盒，未对中心积分。

## 逐片费用

小 $l$ 用真空腿稿 (4)–(5) 后小片的证明。对 $l\ge1$ 直接用
$$
               b'=b,\qquad k'=lk,\qquad a'=l^2a .
$$
这是先作纵推进再换长度单位 $l$。物理位置 $u=l^2u',\ y=l y',\ v=v'$。因迹应力标号为 $-M^2 J_\ell$，所需 Fourier 窗在真实谱上为
$$
             -l^3 F(b')\widehat f_0(k')D(2a'b'-(k')^2).
                                                                    \tag{5}
$$
$D$ 在相应半面的边值两岸都能用。剥去 $l^3$ 后为同一 Schwartz 窗，因 $b'$ 正紧，$\widehat f_0$ 快降，$a'$ 由 $(2a'b'-(k')^2,k')$ 多项式控制。半面支撑给 $u'$ 的正确符号，窗在零边平坦。逆变换换元的体积相消，三阶应力换单位正好抵掉 $l^3$。所以在带撇单位按 $R^\alpha$ 截位置、模谱并按 $R^{-\alpha}$ 避开零边，同真空腿稿的应力矩和尾估计，每片算子范数至多 $C R^\alpha$，误差任意预给逆幂。关键是 $v=v'$，纵向退量也只有 $C R^\alpha$。片数 $O_m(\log R)$。本步不作斜率分片。

合并小片，两侧算子范数和纵退量均为 $O(R^{C_1\alpha}(1+\log R))$，归一前普通误差可按需要取小。$\psi$ 用总 $b$ 正紧带上的两荷光滑乘子，按滤波稿 (4) 后截至 $R^\alpha$，然后分别用同侧 $f_n$。短单位保持 $v$。先取 $C_1\alpha<\epsilon/2$，再缓增 $n$，得所述更准确的界，取 $\epsilon<\min(\nu,3\nu/2-p_0)$ 得 (3)。这一改动只在制备时使用。原波、推进、固定测试和零时面记录都保留原来的紧支 $f$。

[trace]: ../../20261211-ising-c4-03-even-channel/cone/trace.md
[leg]: ../../20261211-ising-c4-03-even-channel/cone/traceleg.md
[reach]: ../../20261211-ising-c4-03-even-channel/cone/reach.md
