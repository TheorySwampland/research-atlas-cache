# 负光向转移的零面磁窗

固定一枚实际切线，采用[磁点型 (1)–(3)](../shellflux/point.md)、[实时间磁场 (1)–(5)](../../20261211-ising-kac-fold/modular/energy.md)、[滑动幂 (2)](../../20261211-tangent-uniqueness/rigidity/upper.md)及其候选输入。下文的探测器估计采用 07 的[能带归纳 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/metric/detector.md)，只在一维空间平移上计算。$2\,du\,dv-dy^2$ 为时空度规，平移相位为 $au+bv-ky$，$E=1+a+b$，$\mathcal E_s=\operatorname{Dom}E^s$。普通能量 $H=(a+b)/\sqrt2$。此处 $\beta<3/4$ 为滑动磁上幂。

## 结论

取复测试 $l(v,y)$，在 $y$ 上紧支，在 $v$ 上为 Schwartz，且
$$
     \widehat l_+(p,y)=\int_{\mathbb R} e^{ipv}l(v,y)\,dv ,
      \qquad \operatorname{supp}\widehat l_+
                      \subset [-C,-c]\times I
                \quad (0<c<C,\ I\ \text{有界}).
$$
记
$$
          T_l=\iint l(v,y)\phi(0,v,y)\,dv\,dy .
$$
点型先在两端有界能带上给此式。任取 $R\ge1$，有
$$
 \boxed{\begin{aligned}
   \|\mathbf1_{Q\le a\le 2Q} T_l\mathbf1_{a\le Q/8,\ b\le R}\|
       &\le C_{l,R,\kappa}\, Q^{-(1-\beta)/2+\kappa}
                             &&(Q\ge1,\ \kappa>0),\\
   \|E^s T_l\xi\|&\le C_{l,R,s}\|E^{1/2}\xi\|
                &&(\mathbf1_{b\le R}\xi=\xi,\quad
                                    0\le s<(1-\beta)/2).
 \end{aligned}}                                                     \tag{1}
$$
输出在 $b\le R$。常数在切线中一致，固定支撑时只需测试的有限个半范数。第一行给出了**衰减**。使用两端紧带的点型估计而不利用转移符号时，同一位置直接给 $Q^{\beta/2}$ 的增长。

## 把转移放到固定矩形

置 $r=Q^{-1/2}$。先沿纵向作实推进 $(u,v,y)\mapsto(u/r,r v,y)$，再按长度 $r$ 换单位到切线 $X_r$，即总换元和动量为
$$
  (u',v',y')=(u/r^2,v,y/r),\qquad
              (a',b',k')=(r^2 a,b,r k).
$$
磁点倍率为 $g_X(r)\le C r^{-\beta}$，见[换元 (5) 后](../shellflux/diagonal.md#缩放磁对)。把 (1) 首行输入记为 $P$，输出另加 $b'\le R$ 记为 $P'$。这不改矩阵元，因为 $b'$ 转移属于 $[-C,-c]$。在新坐标，$P$ 给 $a'\le1/8,\ b'\le R$，$P'$ 给 $1\le a'\le2,\ b'\le R$。故两带内 $k'$ 有界，所需 $a'$ 转移只在 $[7/8,2]$。

选光滑频窗 $\gamma(p_a,p_k)$ 支在 $1/2<p_a<3$ 和固定紧的横频段，对上述所有转移附近恒一。对每个参数 $y\in I$，在 $X_r$ 上取时空 Schwartz 磁算子 $A_y=\phi(F_y)$，其测试的 Fourier 变换为
$$
       \int e^{i(p_a u'+p_b v'-p_k y')} F_y(u',v',y')\,
                                   du'\,dv'\,dy'
                    =\gamma(p_a,p_k)\widehat l_+(p_b,y).
$$
以 $A_y(x)$ 表其沿新横轴平移 $x$。于是第一行的块酉等价于
$$
             g_X(r)\, r \,P'\int_{I/r} A_{rx}(x)\,dx\, P .            \tag{2}
$$
紧带上的平移谱保证截取转移后矩阵元不变。具体可用两端投影先使磁点成为有界块，对其平移轨道作 Fourier 测试，所得分布支撑在两谱集之差中。频窗的平坦处含该差集所需的邻域。其余 $b'$ 转移由 $\widehat l_+$ 消去。

以下两个转移条件分别使用。

* $(A_y(x))^*P=0$，因为伴随把 $a'$ 至少降低 $1/2$。
* 取 $\tau>0$ 充分小，例如 $\tau=c/8$。能量 $D=b'+\tau a'$ 是正类时能量的固定正倍数，$A_y(x)$ 把 $D$ 至少降低 $c/2$。$P$ 在 $D\le R+\tau$ 内。紧 $D$ 带也在通常紧能带内。

## 共同横平移

以下写 $B(x)=A_{rx}(x)$，只在 $x\in I/r$ 使用。对任意固定 $L,N$，
$$
  \|\mathbf1_{D\le L}[B(x)^*,B(x')]\mathbf1_{D\le L}\|
                                  \le C_{L,N}(1+|x-x'|)^{-N}.         \tag{3}
$$
所有 $F_y$ 的 Schwartz 半范数一致。间距大时，各测试在自己中心半径为间距的 $1/8$ 内截断，留下两份严格类空支撑，交换子为零。任一尾项的固定阶半范数有任意幂小量，按[实时间估计 (2)–(3)](../../20261211-ising-kac-fold/modular/energy.md)从两端能带各作用一枚磁场即可。两中心各自的平移与能量截断对易，故无额外增长。小间距也由两端上盖控制。

有
$$
             \int_{I/r}\|B(x)\xi\|^2dx
                         \le C_L\|\xi\|^2,\qquad
                                     \mathbf1_{D\le L}\xi=\xi .      \tag{4}
$$
对单位 $\xi$ 写 $T=\int_{I/r} B(x)^* B(x)\,dx$。因所有磁算子转移都紧支，这些有限区间积分及乘积可在稍大紧能带上计算。记 $J=\langle\xi,T\xi\rangle$，则 $J^2\le\|T\xi\|^2$。将后式展开，交换中间的 $B(x),B(x')^*$。由 (3) 和卷积界，交换子项至多 $C_L'J$。余项由 Cauchy 不等式及交换 $x,x'$ 至多
$$
     \iint \|B(x)B(x')\xi\|^2dx\,dx' \le C_{L-c/2}J .
$$
最后一步用较低能量的 (4)。当 $L<c/2$ 时 $J=0$，故有限次归纳给 (4)。允许 $x$ 变化时同时改变原点测试，因 (3) 及两个转移条件都一致。

## 近距与远距

在 (2) 去掉 $P'$ 取上盖，设 $P\xi=\xi,\ \|\xi\|=1$。对任意 $\lambda>0$，所余积分的范数平方在 $|x-x'|\le r^{-\lambda}$ 上按 (4) 和 Young 不等式至多 $C r^{-\lambda}$。在补集，由 $B(x')^*\xi=0$ 有
$$
    \langle B(x)\xi,B(x')\xi\rangle
             = \langle\xi,[B(x)^*,B(x')]\xi\rangle .
$$
按 (3) 绝对积分至多 $C_N |I| r^{-1+\lambda(N-1)}$，取 $N>1+1/\lambda$ 即够。因此 (2) 的范数至多 $C r^{1-\beta-\lambda/2}$，即得 (1) 第一行。

对第二行将输出 $1+a$ 按二幂段分开，$a\le1$ 另列。在 $a\asymp Q\ge1$ 的段内，$a_{\rm in}\le Q/8$ 部分由第一行，$\kappa$ 取小到 $s+\kappa<(1-\beta)/2$。余下把输入分成 $1+a_{\rm in}\asymp A,\ A\gtrsim Q$，由[点型 (3)](../shellflux/point.md)和固定的 $b$ 带，每一块乘图权后至多 $C_R Q^s A^{(\beta-1)/2}$，对 $A,Q$ 可和。$a\le1$ 部分亦用此法。于是得 (1) 第二行，且其与点型在原域的配对一致。

**范围**　负转移与零有正距。若以此域的真空腿作试验，所得向量恒为零。这里没有给正转移窗或任意实窗同样的有界性。

## 共同频带的加强

令 $\delta_+=\beta-1/2$。在同样的负转移条件下有
$$
 \boxed{\begin{aligned}
    \|\mathbf1_{a\le3Q} T_l \mathbf1_{a\le3Q,\ b\le R}\|
                          &\le C_{l,R}\,Q^{\delta_+/2},\\
     \|E^s T_l\xi\|
           &\le C_{l,R,s,\kappa}\|E^{s+\delta_+/2+\kappa}\xi\|,\quad
    \mathbf1_{b\le R}\xi=\xi,\quad
        0\le s<(1-\beta)/2,\quad \kappa>0 .
 \end{aligned}}                                                     \tag{5}
$$
首行对 $l(v,y)=h(v)f(y)$ 只需 $C_{h,R}\|f\|_2$。在这一行可直接取任意 $f\in L^2(\mathbb R)$，先在紧支光滑测试上定义后延拓。

确实，仍按 (2) 换元，但 $P,P'$ 改用 $a'\le3,\ b'\le R$，$\gamma$ 改为在 $p_a\in[-3,3]$ 及所需横频附近恒一、支在 $|p_a|<4$ 和固定紧横频内。取 $\tau=c/10$，$D$ 仍至少降低 $c/2$，故 (4) 保持，$L$ 取 $R+3\tau$。此时不用伴随消灭。对 $I/r$ 直接用 Cauchy，(2) 中的积分范数至多 $C (|I|/r)^{1/2}$。乘 $r g_X(r)$ 即得首行。对乘积测试，把 $f(rx)$ 提出磁算子，在 Cauchy 中改用 $r^{-1/2}\|f\|_2$，其余费用只依赖 $h,R$。

按 $1+a_{\rm in}\asymp A$ 分段，首行即使乘输出 $E^s$，在 $a_{\rm out}\le 16A$ 上也只付 $C A^{s+\delta_+/2}$。较高输出用 (1) 第一行逐段求和，所得费用有共同上盖。对 $A$ 求和即证 (5) 次行。特别对 $s=0$ 可以用
$$
             \|T_l \xi\|
                  \le C_{l,R}\sum_{A=1,2,4,\ldots}
                         A^{\delta_+/2}\|\mathbf1_{A\le1+a<2A}\xi\|
$$
代替多付的任意小幂。

## 横向只付二次范数

对 $l(v,y)=h(v)f(y)$，(5) 次行及紧接的分段和也只需 $C_{h,R,s,\kappa}\|f\|_2$。更具体地，若 $1\le A\le Q/8$，则
$$
   \|\mathbf1_{Q\le a\le2Q} T_l \mathbf1_{a\le A,\ b\le R}\|
       \le C_{h,R,\lambda}\|f\|_2\,
                      Q^{\delta_+/2}(A/Q)^{1/4-\lambda}
                      \qquad(\lambda>0).                            \tag{6}
$$

回到 (2)，仍把 $f(rx)$ 提出，$B(x)$ 为同一磁算子 $B(0)$ 的平移。新坐标下输入的横动量满足 $|k'|\le C_R\sqrt{A/Q}$。因此对单位输入 $\xi$，函数 $x\mapsto B(0)e^{ik' x}\xi$ 的 Fourier 支撑在上述横频段，且由 (4) 在整轴有二次上盖。此处 (4) 在任意区间成立，用耗尽即可。Fourier 反演和 Cauchy 给
$$
                   \sup_x\|B(x)\xi\|^2\le C_R\sqrt{A/Q}.
$$
按 $|x-x'|\le (Q/A)^{2\lambda}$ 分开双积分。近段由这条上盖，远段仍由伴随消灭和 (3)。以 $|f(rx) f(rx')|$ 作权，两段各用 Young 不等式，积分总量至多
$$
          C_{h,R,\lambda}\,r^{-1}\|f\|_2^2\,
                                         (A/Q)^{1/2-2\lambda}.
$$
乘 $r^2 g_X(r)^2$ 再开方即得 (6)。由于 $s+\delta_+/2<1/4$，可取 $\lambda$ 小到在 $Q\gg A$ 求和后只付 $C A^{s+\delta_+/2}\|f\|_2$。

## 任意转移的不同法向带

若 $l$ 在 $v$ 上 Schwartz、在 $y$ 上光滑紧支，**不再限制转移符号**，令 $P_{A,R}=\mathbf1_{a\le A,\ b\le R}$。对 $Q,R\ge1$ 有
$$
 \boxed{\quad
   \big\|P_{Q/8,R}\,T_l\,\mathbf1_{Q\le a\le2Q,\ b\le R}\big\|
                \le C_l (1+R)^m Q^{\delta_+/2}.
      \quad}                                                       \tag{7}
$$
交换两端时取伴随即可。证明仍按 (2) 换元，先将 $\widehat l_+$ 在 $|p_b|\le R$ 附近以 $|p_b|\le 2R$ 的光滑窗截取。$p_a$ 则只需负段，令 $\gamma$ 支在 $-3<p_a<-1/2$，在 $[-2,-7/8]$ 和所需的 $p_k$ 附近恒一。取
$$
                  D=a'+b'/(8R).
$$
此时 $D$ 至少降低 $1/4$，输入 $D\le 3$。按 (4) 和 $I/r$ 上的 Cauchy 得 (7)。常数对 $R$ 只按多项式增长。确实 $p_k$ 截断只需 $C\sqrt R$，固定阶测试半范数有多项式上盖。在 (3) 用到的 $D$ 带落在 $H\le C R$，而 (4) 只需绝对常数次归纳。

因此当
$$
       r_1,r_2>\delta_+/2,\qquad r_1+r_2>\beta/2
$$
时，$T_l$ 在两侧普通能量图上有
$$
      |\langle T_l\xi,\eta\rangle|
          \le C_{l,R,r_1,r_2}\|E^{r_1}\xi\|\,\|E^{r_2}\eta\|,
                  \qquad \mathbf1_{b\le R}\xi=\xi.                   \tag{8}
$$
先把两端 $b$ 固定在有界带。按 $1+a$ 各自分段。两段可比时费用为大段的 $\beta/2$ 次幂，由[点型 (3)](../shellflux/point.md)得。两段相隔时由 (7) 只付大段的 $\delta_+/2$ 次幂，故各段除去图权后双重求和收敛。再把第二端的 $b$ 放开。若它在 $[B,2B],\ B>2R$，原测试 $\widehat l_+$ 只需保留 $[B/2,2B]$ 附近，以 $[B/4,3B]$ 内的平滑窗截断。对应 $l$ 的每个固定 Schwartz 半范数随 $B$ 任意幂快降，足以支付前述多项式及点型中的 $B$ 费用。余下有限带前面已证。这证明 (8)。
