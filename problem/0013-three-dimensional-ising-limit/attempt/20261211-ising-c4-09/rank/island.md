# 分散窗中的局部原质量

本端 ising-09，Lacia。候选推导。接[超可加费用 (2a)](fee.md#有限表的吸收与一般费用)、[逐层分解 (7)](ladder.md#从增量到全变差)和[原质量稿 (3)](density.md#近端法向的集中)。沿用后两稿的固定场对、两类法向和全部上游输入，包括同窗三次一致严格差。这里允许整窗在质量单位下不紧，也不要求磁荷除以质量有共同上盖。

## 结论

设 $F_W(f)\le1$，$\alpha$ 满足[逐层稿 (1)](ladder.md#量词)，$\delta\to0$。用最大范数盒，记 $\nu=f/|f|$，重叠测度 $d\zeta=\min(1,d\alpha/d\nu)d\nu$。给定任意固定 $\theta>0,\ C<\infty$ 及任意 $L\to\infty,\ e\downarrow0$。取满足下列性质的点集 $E$，每个 $x\in E$ 都有 $r=r(x)>0$，使
$$
           g(r) f(Q_r(x))\ge\theta,\qquad
          g(r) f(Q_{Lr}(x))\le C,\qquad
     \sup_{s\ge Lr}g(s) f(Q_s(x))\le e .
                                                                    \tag{1}
$$
则
$$
               \boxed{\qquad \zeta(E)\longrightarrow0 .\qquad}     \tag{2}
$$
允许读外测度。半径可因点而异。由此排除一族尺度、间距均可有无穷多个量级的分散团块承担重叠。第二项控制增长到大倍数时的原质量本身。它不能直接换成 $g(Lr)f(Q_{Lr}(x))\le C$，后者由首根上盖已自动成立。

## 许多互不相交的局部试验

先设有有限多枚内部不交的 $D_i=Q_{2R_i}(x_i)$，记 $B_i=Q_{R_i}(x_i)$，$B=\bigcup_i B_i$，$D=\bigcup_i D_i$。设
$$
  \alpha(D\setminus B)\to0,\qquad
                d_0=\sup_i\sup_{s\ge R_i}g(s) f(Q_s(x_i))\to0 .
                                                                    \tag{3}
$$
对任意固定 $M$，在每一 $B_i$ 选取可测 $0\le H_i\le M$，写 $f_i=f\mathbf1_{B_i}$、$\alpha_i=\alpha|_{B_i}$、$p_i=\alpha(B_i)$。有
$$
     \boxed{\quad
       \sum_i\left(\alpha_i(H_i)-p_i F_Z(H_i f_i)\right)_+
                                                 \longrightarrow0
                  \quad\text{对全部方向一致} .
     \quad}                                                         \tag{4}
$$
这里不要求 $\sum_i p_i$ 另有正下盖。盒数不入误差。

先假设固定 $0<\eta<1$ 且每个 $F_Z(H_i f_i)\le1-\eta$。令 $H$ 在 $B_i$ 上为 $H_i$，在 $D\setminus B$ 上为零，在 $D^c$ 上为一。取 $t\downarrow0$ 使 $d_0/t\to0$，置 $b=1-t$。在[一般费用 (2a)](fee.md#有限表的吸收与一般费用)中用
$$
        V=b(1-\sigma+\sigma H),\qquad W_0=b,\qquad
                        P(u)=\Theta_0 J_Z(bu).
$$
固定 $\sigma>0$ 充分小，可依赖 $M,\eta$ 和共同常数。终端族为以下两类子窗的并，
$$
                   u(B)=0\qquad\text{或}\qquad F_Z(Hu)\le1-\eta .
$$
第一类有 $Vu\le bu$。第二类用[逐层分解 (5)–(6)](ladder.md#只在给定尺度以内作正扰动)同一凸性估计，给 $q(u)\le P(u)\le\Theta_0w(u)$。两类均在首根前。终端族向下封闭，含全部充分小直径的窗，限制可测。小质量条件可取 $\sigma$ 使 $1+\sigma M<\Theta_0$。

若 $u$ 不在终端，必有某个 $u(B_i)>0$，且 $u$ 不能全在 $D_i$ 内，否则 $Hu\le H_i f_i$。故 $s=s(u)\ge R_i$，且 $u$ 支在 $Q_{2s}(x_i)$ 内。于是
$$
               g(s)P(u)\lesssim g(2s)f(Q_{2s}(x_i))/t
                                      \le d_0/t
$$
到一个共同常数。由 (2a) 得 $F_Z(Vf)<1$。按[逐层分解 (7)](ladder.md#从增量到全变差)，取试验半径为整窗直径，由球质量上盖该步允许，甲乙两类均有 $\alpha(V)\le1+o(1)$。用 $\alpha(1)\to1$ 及 (3) 第一项，得到
$$
                     \sum_i\alpha_i(H_i)\le\sum_i p_i+o(1).        \tag{5}
$$
$\sigma$ 先固定，故不需要关于它的误差速率。

对一般 $H_i$，记 $a_i=F_Z(H_i f_i)$。任取固定 $\tau>0$，把第 $i$ 个方向换成 $H_i/(a_i+\tau)$ 或者常数 $1-\eta$，以使 $\alpha_i$ 读数较大者为准，其中 $\eta=\tau/(M+\tau)$。两者的首根倒数都至多为 $1-\eta$。用 (5) 得
$$
     \sum_i\left(\frac{\alpha_i(H_i)}{a_i+\tau}
                               -(1-\eta)p_i\right)_+
                                        \le\eta\sum_i p_i+o(1).
$$
乘回至多 $M+\tau$ 的分母，再付 $\tau\sum_i p_i$，先送列极限再送 $\tau\downarrow0$ 得 (4)。

## 从各盒读出近支撑

设 $p_i>0$。在 $L^1(f_i)$ 内，取正测度的闭凸集
$$
 \mathcal C_i=\{\beta\ll f_i:\ \beta(w)\le F_Z(w f_i)
                                 \text{ 对每个有界可测 }w\ge0\}.
$$
它包含零且向下封闭。其支撑函数在 $H_i\ge0$ 上为 $F_Z(H_i f_i)$，取该处首根法向即可，零窗直接取零。对一般有号方向，支撑函数等于正部的读数，取使正部取等的测度再限制到正部即可。因此由 $L^1$ 分离定理，$\alpha_i/p_i$ 到 $\mathcal C_i$ 的距离为
$$
             \sup_{0\le H_i\le1}
              \left(\alpha_i(H_i)/p_i-F_Z(H_i f_i)\right).
$$
每行盒数有限，可同时取任意精度的近似最优方向。由 (4) 取 $\beta_i\in\mathcal C_i$ 使
$$
 \sum_i\|\alpha_i-p_i\beta_i\|_{\rm TV}=o(1),\qquad
                   \sum_i p_i(1-\beta_i(1))=o(1).                  \tag{6}
$$
$p_i=0$ 的项取零。对第二式用每枚 $\beta_i(1)\le1$。故可删去总 $p_i$ 为 $o(1)$ 的盒，使余下 $\beta_i$ 的总量一致趋一。

现若还有 $0<r_i\le R_i$，对所有 $i$ 满足
$$
                   \theta\le g(r_i)|f_i|\le C ,
$$
则
$$
              \sum_i\zeta(Q_{r_i}(x_i))\longrightarrow0 .            \tag{7}
$$
确实[原质量稿 (3) 后的固定盒版](density.md#近端法向的集中)可在余下各 $f_i$ 上取甲类 $\beta_i$，与 $\nu_i=f_i/|f_i|$ 在 $Q_{r_i}(x_i)$ 内的重叠一致趋零。这里不需要整个 $B_i$ 在 $r_i$ 尺度有界。先把 $\alpha_i$ 换成 $p_i\beta_i$，总误差由 (6) 付清。在第 $i$ 盒，$\nu$ 是 $m_i\nu_i$，$m_i=|f_i|/|f|$，故每份重叠至多为两份单位测度的重叠乘 $\max(p_i,m_i)$。这些乘数之和至多二。得到 (7)。

## 选盒

反设 (2) 沿子列有固定正下盖 $a$。先删去那些有某个半径 $r$ 满足 $\zeta(Q_r(x))<a_0\nu(Q_r(x))$ 的点，总共至多删去 $C_3a_0$ 的 $\zeta$ 质量。确实由 Besicovitch 覆盖定理，可按中心选有界重叠的这些盒，对每盒应用所列不等式。半径可以先限在有界段再增大，或因支撑有界而直接限到固定试验的支撑直径两倍。两测度对体积绝对连续。取 $a_0>0$ 足够小，剩余 $E$ 的重叠外测度至少为 $a/2$。

每点取 (1) 中的一枚 $r$。按 $Q_{Lr/8}(x)$ 取内部不交的子族，使五倍盒覆盖剩余 $E$。固定试验下 $r$ 有正下盖和有限上盖，前者由密度有界和 $g(r)\lesssim_f r^{-\beta}$，后者由 $g(r)|f|\to0$。故可取有限族，如按半径递减的二幂段逐段选取，在每段中取极大不交族。记入选中心和原半径为 $x_i,r_i$。由 (1) 与上一步保留性质，
$$
   a/2\le\sum_i\nu(Q_{5Lr_i/8}(x_i))
           \le (C/\theta)\sum_i\nu(Q_{r_i}(x_i))
           \le \frac{C}{a_0\theta}\sum_i\zeta(Q_{r_i}(x_i)).
                                                                    \tag{8}
$$

最后在 $L^{1/2}\le 2^j\le L/16$ 选一个对所有盒通用的整数 $j$，令 $R_i=2^j r_i$。各候选 $j$ 的环带 $Q_{2R_i}(x_i)\setminus Q_{R_i}(x_i)$ 在 $i,j$ 之间内部不交且 $\alpha$ 总量至多一。可令所选一层环带的总 $\alpha$ 质量为 $O(1/\log L)$。对 $R_i\le s\le Lr_i$，
$$
      g(s)f(Q_s(x_i))\le C' (r_i/s)^{\alpha_0}\le C' L^{-\alpha_0/2},
$$
其中 $\alpha_0>0$ 为滑动下幂。更大半径用 $e$。因此 (3) 成立，且 $g(r_i)|f_i|\in[\theta,C]$。由 (7) 与 (8) 矛盾，证毕。

(2) 没有排除向外有许多相互分离的正密度尺度，也没有排除 $g(s)f(Q_s(x))$ 在远处虽小，$g(r)f(Q_s(x))$ 却随 $s/r$ 无界的情形。
