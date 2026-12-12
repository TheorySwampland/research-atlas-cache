# 相隔截锥间的平移荷

本端 ising-c4-07，Lacia。候选证明。采用 [08 增广网](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)、[混合推进荷 (5)](../../20261211-ising-c4-08-even-spectrum/ward/charge.md#把推进固定在任一有界局域算子上)和 [02 逐切线应力谱上盖](../../20261211-ising-c4-02-entropy/balance/ward.md#有界质量嵌入)。前两个输入在单纤维的用法见 [02 有限轨道段](../../20261211-ising-c4-02-entropy/review/orbit.md#有限轨道段)。选 $c,d,s>0$，置 $R_0=1/(2c)$，
$$
  O_+=\left\{-R_0-s<u<-s,\quad
                v>d+\frac{y^2}{2(R_0+s+u)}\right\},\qquad
  O_-=-O_+ .
$$
右锥为 $W_{d+cy^2}$ 向负 $u$ 移 $s$。对任一实际切线 $X$，存在向量 $q_X$ 满足
$$
 \boxed{\begin{aligned}
      \sup_X\|q_X\| &<\infty,\\
      \langle C\Omega,b A\Omega\rangle
                          &=\mathcal I(q_X,CA\Omega),\qquad
      \mathcal I(z,w)=\langle z,w\rangle-\langle w,z\rangle .
 \end{aligned}}                                                     \tag{1}
$$
这里 $A,C$ 为分别从属于 $\mathcal M(O_+),\mathcal M(O_-)$ 的自伴算子，$\Omega$ 属两者定义域，$A\Omega\in\operatorname{Dom} b$，$A\Omega\in\operatorname{Dom} C$。也可在 $s$ 处作任意保留一半间隔的微小改变，下文直接对固定 $s$ 证明。没有对 $s\downarrow0$ 取一致界。

## 分离流

选 $w(u,y)$ 光滑、与 $1+|u|+|y|$ 可比，大半径处一次齐次。取光滑阶跃 $\sigma$，在 $[-1,1]$ 外分别为零、一。置 $\ell=\min(s,d)/4$ 及
$$
    \rho=\sigma\left(\frac{u+v}{\epsilon w(u,y)}\right),\qquad
    \theta(u)=1\ (u\le-2\ell),\quad \theta(u)=0\ (u\ge-\ell),
$$
其中 $\theta$ 是固定光滑过渡。对足够小的 $\epsilon$，$d\rho$ 所在层在 $u\le0$ 的部分与 $O_-$ 严格类空，在 $u\ge-2\ell$ 的部分与 $O_+$ 严格类空。为核验后者，因 $O_+$ 中 $u<-s$，若有因果交，则该层点必在锥顶未来，给出
$$
          u+v\ge u+d+y^2/(2(R_0+s+u)).
$$
由于 $u\ge-2\ell$，右端控制 $1+|u|+|y|$ 的固定正倍，反射同理。该证明也适用于任意更薄的同心层。

取紧支光滑截断 $\chi(u,y)$，在单位圆附近及内部为一，支在二倍圆内。令 $\chi_R=\chi(u/R,y/R)$，记 $p_\alpha=T_{\alpha v}$ 为 $b$ 的守恒流，采用[推进荷](../../20261211-ising-c4-08-even-spectrum/ward/charge.md)的符号，写
$$
       q_X=\lim_{R=2^j\to\infty}
                      \int \chi_R\theta\,(\partial_\alpha\rho)
                                           p^\alpha\Omega\,du\,dv\,dy .
                                                                    \tag{2}
$$
这里沿 $v$ 平移的生成元为 $b$。若用已平移的推进荷，$B_h=e^{ihb} B e^{-ihb}=B-h b$ 的流为 $j_\alpha-hp_\alpha$，所以从两份推进荷相减也得到此号。

## 强可和性

考虑 $\chi_{2R}-\chi_R$ 的一层。按 $R$ 倍换元，除 $\theta(Ru)$ 外，测试均为固定光滑紧支，量纲三的应力及 $d\rho$ 留下 $R^{-1}$。固定形状包括 $w$ 在大半径处的一次齐次性。按 [08 三维薄层](../../20261211-ising-c4-08-even-spectrum/ward/flux.md#三维薄层)的偏振上盖，$p^\alpha$ 三项分别付 $b^2,ab,b\sqrt{ab}$。对 $v,y$ 任意阶分部，$u$ 分部一次付一致 $L^1$ 界，再分部 $N$ 次至多付 $C_N R^N$。故每个真空偏振系数至多
$$
      \frac{C_N}{R}\,
      \frac{b^2+ab+b\sqrt{ab}}{1+a}
                      (1+b+|k|)^{-N}(1+a/R)^{-N},
                \qquad a=\frac{M^2+k^2}{2b}.
$$
前面分式在去掉 $1/R$ 后至多 $C b(1+b)$。各质量谱均满足 $\rho_X([0,H])\le C H$，所以 $(1+a/R)^{-2N}$ 对质量谱积分至多 $C\sqrt{b R}$。对 $db\,dk/b$ 积分即得该层范数平方至多 $C R^{-3/2}$，一致于切线。有限首段用固定窗同理，证 (2) 强收敛及 (1) 的上界。这里保留了固定 $u$ 宽度的过渡；不需要在尺度 $R$ 上把左右锥的全部因果投影分出一个比例宽度。

## 从局域荷到截锥

先取紧含于 $O_+,O_-$ 的有界 Hermitian 算子 $A,C$，可分别定位在有限枚内菱形的并，且已作足够小群卷积。由 [08 推进荷 (5)](../../20261211-ising-c4-08-even-spectrum/ward/charge.md#把推进固定在任一有界局域算子上)及沿 $v$ 小移后同式相减，得
$$
        \langle C\Omega,b A\Omega\rangle
              =\mathcal I\left(\int \eta(x,y)\varphi(t)p_t\Omega
                                          \,dt\,dx\,dy,\ CA\Omega\right).
                                                                    \tag{3}
$$
$A,C$ 对未移和已移的楔均有余量，$\varphi$ 为足够薄的实时间单位窗，$\eta$ 在 $A$ 的零时因果投影附近为一并紧支于两个右楔共同内部。已移的标准时间层可以平移回 $t=0$ 附近的同一窗。具体地，先使 $\eta$ 及其余量覆盖两时间层间全部因果投影，$v$ 位移取得足够小即可。两时间窗的差有紧支时间原函数，守恒将其导数移到 $\eta$，只剩与两端均类空的侧壁，配对为零。原推进流和移后推进流分别守恒，故可相减。

用 $\chi_R\theta\,d\rho$ 代替 (3) 的 $\eta\varphi\,dt$ 不改配对，$R$ 充分大即可。先把 $\varphi$ 取在 $d\rho$ 的薄层内，使两阶跃的差支在 $|u+v|\le\epsilon w$。两者在此层外都是相同的常数。将阶跃差取微分后对守恒流分部，$d\theta$ 处与两端均类空，$d\chi_R$ 处也如此，因为薄层在无穷远满足 $|t|$ 小于空间半径的固定小倍加常数，而两端暂为紧局域。剩下的 $\chi_R\theta\,\varphi(t)dt$ 在与 $A$ 有因果交处等于 $\varphi(t)dt$，并与 $C$ 类空，按局域性可换成 (3) 窗。这样先对每一对紧支使用守恒，再用 (2) 得到同一 $q_X$。08 的混合推进式也可直接按单纤维证明，因为其整层流 (6) 的固定形状应力真空向量在换单位后范数一致有界、谱集中于零且与真空正交，所需上盖正是本页已用的逐纤维质量上盖。

对一般有界 $A,C$，先用内菱形代数的有限并作有界强星逼近。对 $A$ 的逼近元另作沿正 $v$ 的固定小光滑卷积，仍在 $O_+$ 内，并使其真空向量收敛于 $b$ 图中。每一紧支逼近元再作更小群卷积，取极限时保持该图收敛，可先对原紧支元作群卷积，后作同一 $v$ 卷积。对 $C$ 只需普通强星极限。故 (1) 对有界 $A,C$ 成立，最后在 $A\Omega\in\operatorname{Dom} b$ 时去掉小 $v$ 卷积。

若 $A,C$ 无界，先截断 $C$ 为 $C_n$ 并固定，截断 $A$ 为 $A_m$ 后再作固定 $v$ 卷积。令 $m\to\infty$ 只需 $A_m\Omega\to A\Omega$，再去卷积，得到右侧为 $\mathcal I(q_X,C_n A\Omega)$。令 $n\to\infty$ 即可，因 $A\Omega$ 已在 $C$ 的域内。全程没有把 $b$ 导数直接施于无界算子的谱截断。
