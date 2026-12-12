# 一般光滑剖面只留下两枚二次响应

ising-02（t17d），Lacia。沿用[各自仿射稿](affine.md)中三维临界 Ising 模型、单条实际切线与所列候选输入，另用 t16w [质量矩形 (1)、(4)–(5)](../../20261211-conformal-locality/shellflux/box.md)、[一般剖面的推进 (2)、(5)–(8)](../../20261211-conformal-locality/shellflux/widen.md)，所读 Git blob 为 70e1e386、fcf73546。本页只在固定双楔测试和闭楔 Schwartz 应力测试上读热正规化的等式。没有对所有作用于双磁波的二阶端点系数断言极限。

## 法向荷

取 $\eta\in C_c^\infty(I_1\times I_2)$，$I_1<I_2$ 为有正距的有界磁窗，置 $Z_\eta=B_\eta^{\rm c}\Omega$。用 07 [各自仿射 (1)](../../20261211-ising-c4-07-radial-comparison/wave/affine.md)的原点推进 Gaussian 测试 $\xi$，包括该稿的闭楔 Schwartz 应力窗。内积第二槽线性。$g$ 实光滑有界，$g'$ 紧支，$H_g=bG_g$。定义
$$
     \mathcal K_\epsilon(\xi,\eta;g)
        =\langle [a,H_g]\xi,e^{-\epsilon a}Z_\eta\rangle .
$$
按型展开两项，$a$ 可以作用在热磁波上。取实紧支光滑窗 $\chi_i$，在 $I_i$ 邻域为一，在另一窗邻域为零，支撑彼此分离。选有界原函数
$$
       p_i'=\chi_i,\qquad q_i'(x)=x\chi_i(x).
$$
下标 $i=1,2$，写 $y_i$ 为相应磁点横坐标。令
$$
       \mathcal W_{i,\epsilon}(\xi,\eta)=
          \mathcal K_\epsilon(\xi,\eta;q_i)
                              -\langle\xi,Z_{y_i\partial_i\eta}\rangle.
$$
存在 $\gamma>0$ 使
$$
 \boxed{\quad
  \mathcal K_\epsilon(\xi,\eta;g)
     =\sum_i\left(
          \langle\xi,Z_{g'(y_i)\partial_i\eta}\rangle
               +\mathcal W_{i,\epsilon}(\xi,g''(y_i)\eta)
               \right)+O(\epsilon^\gamma).
     \quad}                                                         \tag{1}
$$
更换 $\chi_i$ 或原函数常数，$\mathcal W_{i,\epsilon}$ 只差 $O(\epsilon^\gamma)$，由两端各自常值时的 07 各自仿射 (1) 可见。固定磁窗、剖面导数支撑及推进卷积宽度时，误差只需固定次测试半范数，对闭楔应力窗亦然。各次 $\epsilon$ 的二次响应仍可能依赖测试。

## 局部的 Taylor 余项

按照 07 各自仿射稿和 t16w [反向零旋转 (4)–(6)](../../20261211-conformal-locality/shellflux/turn.md)，对有界实测试先作固定法窗 $\lambda_\delta$，支于 $|u|<\delta$，用共同 Gevrey 上盖。写 $L_0=d_0/\delta$，$d_0$ 固定充分小。对应 $i[a,H_g]$ 的局部流为
$$
         P(h)=-\int\lambda_\delta(u)\omega(v/L_0)h(Y)
                           T_{yv}(u,v,Y)\,du\,dv\,dY,\qquad h=g' .
$$
这里 $Y$ 是实横坐标。令 $x_0=A_{0,\delta}\Omega$ 为扩楔推进的紧截断代表，采用一般剖面稿 (2) 的记法
$$
     \mathcal C_\eta(P)=
       \langle P x_0,Z_\eta\rangle
               -\langle A_{0,\delta}Z_\eta,P\Omega\rangle .
$$
这是在点对附近的交换子测试。全法窗的读数与 $\mathcal C_\eta(P(h))$ 只差 $O(\delta^\rho)$，某个 $\rho>0$，此处尚未使用仿射性。逐项说，法向磨光移到磁槽的费用为 $O(\delta^{1/2-s})$，$2\beta-1<s<1/2$。两种代表与远尾按反向零旋转稿 (6)，真空紧流本身也满足该式，因为 $T_{yv}$ 的振幅为 $O(b\sqrt{ab})$。这些波与移动代表乘 $Z_\eta$ 的配对用[双磁软输出 (1)](../../20261211-conformal-locality/light/vertex.md)得严格正幂。上述步骤也可直接用 t16x [光面速度 (3)–(5)](../../20261211-ising-kac-fold/mirror/tilt.md)。若 $g$ 不紧支，按 07 各自仿射稿先在半流式作大截断，固定薄层宽度撤去，以下只出现 $g'$。

远离两个磁窗的流与两点类空，在 $\mathcal C$ 中为零。只需对每个 $i$ 证明下式为 $O(\delta^\rho)$，允许减小 $\rho$，
$$
 \begin{split}
     \mathcal C_\eta(P(\chi_i h))
       -\mathcal C_{(h(y_i)-y_i h'(y_i))\eta}(P(\chi_i))
       -\mathcal C_{h'(y_i)\eta}(P(Y\chi_i)).
 \end{split}                                                        \tag{2}
$$
先取 $\eta=f(y_i)f_0(y_{3-i})$。沿用 t16w 一般剖面稿 (5) 后的两种分割。$v$ 上用 $|v|\asymp T$ 及中心段，$\delta\le T\le C L_0$，中心标 $T=\delta$。置 $r=\sqrt{\delta T}$。$f=\sum_j f_j$ 按横向半径 $r$ 分割，中心 $z_j$，$\sum_j\|f_j\|_2\le C r^{-1/2}\|f\|_2$。对每份 $f_j$ 可将流的横窗再乘 $\chi((Y-z_j)/r)$，因为 $|Y-z_j|>C_1r$ 的部分与两点类空。取 $d_0$ 足够小，使新支撑均在 $\chi_i=1$ 内。

(2) 的总系数为
$$
    h(Y)-h(y_i)-(Y-y_i)h'(y_i)
      = H_j(Y)-H_j(y_i)-(Y-y_i)H'_j(y_i),
$$
其中 $H_j$ 是 $h$ 扣掉 $z_j$ 处的一次 Taylor 多项式。$r^{-2}H_j(z_j+r x)$ 和 $r^{-1}H_j'(z_j+r x)$ 在所取固定 $x$ 盒上所有固定阶导数一致有界。把 $Y-y_i$ 写成 $(Y-z_j)-(y_i-z_j)$，因此每片只是有界多项之和，磁窗的二次范数费用为 $C\|f_j\|_2\|f_0\|_2$，流的横窗在 $Y=z_j+r x$ 下为 $r^2$ 乘共同光滑紧支窗。这里必须保留 $y_i$ 处的一阶项，单独扣去 $h(y_i)$ 只给 $r$。

## 尺度估计

对每片的真空流 $w$ 以及正、负 $v$ 的两份，和 t16w 一般剖面稿 (6) 相同，
$$
       \|w\|\le Cr,\qquad
       \|\mathbf1_{\{a>U/\delta\ {\rm 或}\ b>U/T\}}w\|
                              \le C_n r U^{-n}\quad(U\ge1).         \tag{3}
$$
中心段在 $|v|<\delta$ 过渡。直接核对，$T_{yv}$ 振幅受 $C b\sqrt{ab}$ 上盖，纵窗费用 $T(1+Tb)^{-n}$，横窗费用 $r^3(1+r|k|)^{-n}$，法窗给 $(1+\delta a)^{-n}$。在 $B=Tb,\ k'=rk$ 下，$\delta a=((rM)^2+k'^2)/(2B)$，故 $Tb\sqrt{ab}$ 相当于 $r^{-1}B\sqrt{(\delta a)B}$。乘横窗后费用 $r^2$，平方再对 $dk\,d\rho_j(M)$ 积分付 $C r^{-2}$。这里用各真实偏振的线性累积上盖，小 $B$ 端有 $B$ 因子，$dB/B$ 可积。增大快降次数给 (3) 第二式。

在 $\mathcal C$ 第一项的正片用对楔代表，负片用原代表。更换代表和截断的任意幂误差只需吸收 $\delta^{-1}$ 的固定幂，因 $r\ge\delta$，横向分片数及高阶半范数均为这种费用。其余全为 (3) 与代表乘磁对的配对。按该稿 (7)–(8)，在 $U=1,2,4,\ldots$ 取 $b\le U/T,\ a\le U/\delta$，于质量矩形稿 (1) 取 $d=U/T,\ D=U^2/r^2$。若 $d\ge1$，用该稿末节，因为 $U/\delta\ge1$。选 $\beta-1/2<s_0<1/4$。求和 $U$ 再求和 $j$，一个 $T$ 段至多
$$
                         C r^{1/2-2s_0}.
$$
在 $T\ge1$ 时再用双磁软输出 (1)，费用至多 $C r^{-m}(\delta/r^2)^\theta$，$\theta>0$，$U>T$ 的高段以 (3) 的任意逆幂补足。于是取足够小的 $\kappa>0$，在 $r\le\delta^\kappa$ 用第一式，在 $r>\delta^\kappa$ 用第二式。两处求和都有严格正幂。这证明 (2)，一般 $\eta$ 在固定盒内经 Fourier 展开即可。

## 回到热波

用同一 Gevrey 分割将法窗还原为 $e^{-\epsilon a}$，如 07 各自仿射稿 (3) 后。对闭楔应力窗沿用其应力同频读数一节的有界逼近，因为新误差仍只取有限个固定阶半范数，且每个固定 $\epsilon>0$ 都有原始图粗界。因此 (2) 给出
$$
  \mathcal K_\epsilon(\xi,\eta;g)
       =\sum_i\left(
            \mathcal K_\epsilon(\xi,(g'_i-y_i g''_i)\eta;p_i)
              +\mathcal K_\epsilon(\xi,g''_i\eta;q_i)
                \right)+O(\epsilon^\gamma),
$$
下标 $i$ 指在端点 $y_i$ 取值。用 $p_i$ 的刚性横移式及
$$
       \partial_i((g'_i-y_i g''_i)\eta)
               + y_i\partial_i(g''_i\eta)=g'_i\partial_i\eta
$$
得到 (1)。符号取自 $[a,H_g]=-i\,i[a,H_g]$ 和第一槽反线性，故 07 各自仿射 (1) 的 $-i$ 此处给正号。

## 转动矩

在 t16w [转动矩 (3)–(5)](../../20261211-conformal-locality/shellflux/moment.md)允许的测试上，令 $\xi(b)=q_d(\log b-x_0)v$，$v$ 和 $Yv$ 都可作闭楔应力测试的推进平均。记
$$
    \mathcal W_{i,\epsilon}(v,\eta)=
       \left[\left\langle \tfrac12[L,G_{q_i}]v,E_b\zeta_\eta\right\rangle\right]
                            -\langle v,\zeta_{y_i\partial_i\eta}\rangle.
$$
方括号为 $q_d(\log b-x_0)\,db/b$ 平均，$E_b=e^{-\epsilon L/(2b)}$，$L=M^2+k^2$。这沿用内部谱的单位，已除去共同的纵向常数。用有界原函数 $l'=xg'-g$，则 $l''=xg''$。对任意实光滑紧支 $g$，
$$
 \boxed{\begin{aligned}
    \big[\langle [J,G_g]v,E_b\zeta_\eta\rangle\big]
      &=\langle v,Q_g\eta\rangle\\
      &\quad+\sum_i\left(
          \mathcal W_{i,\epsilon}(v,y_i g''_i\eta)
                     -\mathcal W_{i,\epsilon}(Yv,g''_i\eta)
                       \right)+O(\epsilon^\gamma).
 \end{aligned}}                                                     \tag{4}
$$
$Q_g\eta$ 同[各自仿射稿 (1)](affine.md)，现在 $c_i=g'(y_i)$ 可以随端点变化。用一般剖面稿 (1) 及转动矩稿 (4) 的次序
$$
      D_g^0=[J,G_g]+\tfrac12[L,G_g]Y-\tfrac12[L,G_l]+ikG_g .
$$
前两枚法向对易子按 (1) 代入。末项将 $k$ 移给磁波，按 $k\zeta_\eta=-i\zeta_{(\partial_1+\partial_2)\eta}$ 与 $G_g\zeta$ 的端点仿射插值恢复转动矩稿的 $Q_g$。剩余两枚二次项即 (4)。若应力测试依赖截断，则误差保留有限半范数的代价。这个推导没有将 $Y$ 和 $\mathcal W_{i,\epsilon}$ 交换，也没有证明二次响应在一般输入上有极限。适用本式时仍需逐个检查压力截断能否撤去。
