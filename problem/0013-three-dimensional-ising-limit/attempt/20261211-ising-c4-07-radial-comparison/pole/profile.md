# 光面剖面给出两侧混合磁词的实性

ising-07，Lacia。三维最近邻、单位耦合、精确临界、零场、无限体积自由态。使用[比例稿 (2)](ratio.md)的归一余项列，把其中虚度比段换成 $I\Subset(0,1)$。沿用 08 [两岸差 (1)][below]、[真空交换 (1)][cross]、[共同磁项 (4) 之前的点型读数][half]，06 [长度尾][scan]，02 [逐切线增广网][orbit]，08 [剖面代数 (1)–(2)][shape]及所引上游的候选前提。此处不以未截的同号响应在两普通能量槽上有楔交换为前提。

## 磁词与点源

逐项在 $X_i$ 上记 $q=q_i\to\infty$，$d=d_i\in I$，$c=c_i$ 为实系数，$r=r_i\ge q^{-\eta}$，$\ell=\cos$ 或 $\sin$。用相位 $au+bv-ky$，$2ab=M^2+k^2$，$E=1+a+b$，外谱测度 $db\,dk/b$。在 $b$ 标架置
$$
 \begin{aligned}
 w_i&=\big(\mu(\ell(qx))J[(d+m^2/q^2)^{-1}]-c\Phi\big)/r,\quad
                   \Phi=J1,\\
 W_i(f)&=ib\widehat f(k) w_i,\quad W_i(0)=ibw_i,\\
 \|\mathbf1_{M\le L}w_i\|&\le C L^{\delta+\eta}\quad(L\ge1),
             \qquad\delta=\beta-1/2,\quad
              0<\eta<1/20,\quad\beta<3/4 .
 \end{aligned}                                                        \tag{1}
$$
这里 $m$ 是单磁质量，$M$ 是全输出质量，$x$ 是内部位置。$W_i(0)$ 指横窗为零点质量，$f$ 为实光滑紧支横窗时取第一种读法。$|c|/r$ 至多固定 $q$ 幂。

若 $X_i\to X$，平移涂抹 $z_i(F)=ib\widehat F(a,b,k)w_i$ 对固定实紧支光滑 $F$ 有共同弱极限，则 $W_i(0)$ 在下列负图上有对应的弱极限 $W$。允许先取子列。取
$$
       (\beta+\eta)/2<s<1/2,\qquad
       \mathcal G_s=\operatorname{Dom} E^s(1+b)^l,\qquad l\ge 4
$$
其中 $l$ 是固定整数。给定 $B=\prod_{j=1}^n\phi(h_j)$，$\phi$ 为 $X$ 的时空磁场，$\Omega$ 为真空。$h_j$ 是光滑紧支测试，次序任意。假定每个支撑上的点 $p_j=(u_j,v_j,y_j)$ 都满足

* $u_j\ne0$，并与零点严格类空。
* $u_j$ 和 $u_k$ 异号时 $p_j,p_k$ 严格类空。

则
$$
 \boxed{\quad L_W(B):=\langle W,B\Omega\rangle-
                               \langle B^*\Omega,W\rangle=0 .\quad}    \tag{2}
$$
更精确地，在原切线上以相同测试取 $B_i$ 就有 $L_{W_i(0)}(B_i)\to0$。同一侧无两两类空要求。任意源点可把所有坐标作共同平移。配对取第二槽线性。

先证图界。由 $a=(M^2+k^2)/(2b)$，$E^{-2s}$ 对 $dk$ 积分至多
$$
         C_s b^{1/2}(1+b+M^2/(2b))^{1/2-2s}.
$$
这里 $2s>1/2$，而 $4s-1>2(\delta+\eta)$。故按 (1) 对 $M$ 作二幂求和，再对 $b(1+b)^{-2l}\,db$ 积分给
$$
                    \|W_i(0)\|_{\mathcal G_s^*}\le C .               \tag{3}
$$

例如 $b\ge1$ 时可用 $(1+b+M^2/(2b))^{1/2-2s}\le C b^{2s-1/2}(1+M^2)^{1/2-2s}$，小 $b$ 时无此损失。略减 $s,l$ 后同证，故截高能余项一致趋零。在紧带上时空近似单位给点波的图逼近，横向近似单位亦然，均对 $i$ 一致。由此在强收敛的测试上，点波弱极限由涂抹后的弱极限唯一确定，且 $z(F)=\int F(p)U(p)W\,dp$。也可先对每个平移光滑磁词真空向量取配对，用[原列磁窗传递](record.md#直接在原列检出余项)及 (3) 延至整个图。这里的图稠密性可由真空循环性后作共同平移卷积得到。

## 平直双楔

写 $W_+=\{u<0<v\}$，$W_-=-W_+$。设 $C_i,D_i$ 为相应开楔代数中有固定平移余量的有界元，平移光滑且所有固定阶平移导数的范数有共同上盖。先固定光滑横窗 $f$。有
$$
                            L_{W_i(f)}(C_iD_i)=o(1) .               \tag{4}
$$
允许 $C_i,D_i$ 随 $i$ 变化，任一因子可为一。证明对原磁型使用 08 [真空交换 (1)][cross]，在有余量的另一楔上直接付 Tomita 图。具体取 $\eta<\nu_1<\nu_2<1/20$，同 [08 共同磁项][half]，按 $\nu_2$ 选两岸差图，取充分小固定 $\tau>0$ 后作宽 $q^{-\tau}$ 的实消矩密度，再选足够大的消矩阶。

相应实型 $P_i^\pm$ 取 $i[H,T^\pm]$ 的实调制组合，已减 $c$ 倍的真实磁导数，且除过 $r$。真空腿在某个固定普通负图上与 $W_i(f)$ 只差 $O(q^{\eta-\nu_1})$，两型在两个固定普通负图间的差亦如此。前者在小能量带用 $d+(k^2-2\epsilon qk)/q^2$ 代入的误差估计，见 08 [半轴稿 (3)–(4)][half]。后者直接用 [08 两岸差 (1)][below]。磁导数以光滑近似单位及真实局域性处理。省略 $i$ 后，配对为
$$
 \begin{aligned}
 \langle W(f),C D\Omega\rangle
   &=\langle C^* P^+\Omega,D\Omega\rangle+o(1)\\
   &=\langle P^+ C^*\Omega,D\Omega\rangle+o(1)\\
   &=\langle C^*\Omega,P^- D\Omega\rangle+o(1)\\
   &=\langle C^*\Omega,D P^-\Omega\rangle+o(1)
     =\langle D^* C^*\Omega,W(f)\rangle+o(1).
 \end{aligned}
$$
第二、四行分别用 $S_-D\Omega=D^*\Omega$、$S_+ C^*\Omega=C\Omega$。按假设这两项有共同任意阶平移图。第一行中分布作用在乘积上，$CD$ 也有各阶图。这一步只在两侧各换一次真空腿，不在另一侧任意激发上尝试交换整个响应。

## 固定剖面下点波不动

令 $g$ 为实光滑紧支剖面，在零的一个开邻域消失。记
$$
      H_g=b\int g(Y+x)\,\mu(dx),\quad V_g=e^{iH_g},\quad
      Y=i\partial_k,\quad \Lambda^2=\int x^2\,\mu(dx).
$$
这里均用各原切线的算子。由 [02 二次型][local]及 [06 传播尺度][scan]，$V_g$ 与 $b$ 强对易，$V_g,V_g^*$ 在 $\mathcal G_{1/2}$ 上有共同界。确切地，$\sqrt a$ 图范数至多增加 $C_g\|\sqrt b\,\cdot\|$，再加上 $1+b$ 并对正紧 $b$ 带取直和即可。用插值及对偶也有 $\mathcal G_s,\mathcal G_s^*$ 的界。

对 $f$ 的支撑严格内含于 $g$ 的零区，
$$
                  \|(V_g^{\pm1}-1)W_i(f)\|_{\mathcal G_s^*}
                                     \longrightarrow0 .             \tag{5}
$$
证明可先截 $b\le B$，大端由 (3) 与 $b$ 的交换一致去掉。前半段 $b\le B$ 中，$Y$ 在 $\operatorname{supp} f$ 时，按联合位置谱有
$$
          |e^{\pm iH_g}-1|\le C_{g,f} B\,\Lambda^2 .
$$
因为 $g(Y+x)$ 非零时 $|x|$ 有严格正下界。这里先对普通向量使用。

对 (1) 中第一项，$b\le B$ 的普通范数至多 $C_{B,f,I} q^{\delta+\eta}$。由 t16w [单磁支撑 (2)][scalar]及 06 [输入端余弦分割][scan]，其 $\Lambda>q^{-1/2}$ 尾为任意 $q$ 负幂。具体在 $q e^{-\sqrt d q|t|}$ 的余弦核上切掉 $|t|\gtrsim q^{-1/2}$，切下部分每个固定快降半范数都含 $e^{-c_I\sqrt q}$，剩余支撑选在 $|t|\le q^{-1/2}$，内部乘子与 $\Lambda$ 交换。故第一项费用至多 $C_{B,f,I} q^{\delta+\eta-1}+o(1)$。

对 $\Phi$ 项，固定 $i$，把 $J1$ 换成 $J[\varphi(m/L)]$，$\varphi$ 为实偶 Schwartz 函数，$\varphi(0)=1$，其 Fourier 支在 $[-1,1]$。只见 $\Lambda\le1/L$，费用至多 $C_{i,B,f}L^{\delta-2}$。令 $L\to\infty$，(3) 的质量和给逼近列在负图的收敛，故该项严格不动。不能在两部分各自的大 $b$ 端使用统一的原列上盖，那里须先合并再用 (3)。这证明 (5)，再由横向近似单位即得 $W_i(0)$ 的 (5)。原点版本不需要使用 $\delta_{Y=0}$ 的普通向量演算。

## 一个剖面安放两侧

只须在给定的有限插入点附近证明 (2)，然后对测试分割。写
$$
             h_j(z)=v_j-(y_j-z)^2/(2u_j).
$$
对 $u_j>0,\ u_k<0$，有
$$
 \max_{z\in\mathbb R}(h_j(z)-h_k(z))
      =v_j-v_k-\frac{(y_j-y_k)^2}{2(u_j-u_k)}<0 .
$$
又 $u_j>0$ 时 $h_j(0)<0$，$u_k<0$ 时 $h_k(0)>0$。在无穷端前者趋于负无穷，后者趋于正无穷。于是能取同一个实光滑紧支 $g$，原点邻域为零，且
$$
               h_j(z)<g(z)<h_k(z)
                      \quad(u_j>0,\ u_k<0,\ z\in\mathbb R).        \tag{6}
$$
缺一侧时只保留另一侧的不等式。可在每点选严格夹在中间的常数，零附近和无穷外取零，再用非负光滑单位分拆。各不等式在所有插入点的充分小邻域上仍有余量。在 (6) 下，$u_k<0$ 的插入位于 $W_g$，$u_j>0$ 的插入位于其开类空补。按 [08 剖面 (1)–(2)][shape]，相应代数为 $V_g\mathcal M(W_\pm)V_g^*$。逐枚切线使用，**不需预先证明剖面酉在变化切线上的收敛**。

先令 $C_i,D_i$ 分别在上述两代数中，均有一致有界的任意固定阶平移导数。令 $C'_i=V_g^* C_i V_g$，$D'_i=V_g^*D_i V_g$。这些元及伴随在 $\mathcal G_{1/2}$ 上有共同上盖。在共轭前这由整数平移图上界及插值得出，在共轭后用上节的图界。具体整数 $l$ 的 $b$ 权可按 Leibniz 展开，$E^{1/2}$ 由 $E^0,E^1$ 插值。由 (5)，
$$
             L_{W_i(f)}(C_iD_i)
               =L_{W_i(f)}(C'_iD'_i)+o(1),                          \tag{7}
$$
因为 $V_g\Omega=\Omega$。这里取横窗 $f$ 支在零点附近。

$C'_i,D'_i$ 各在平直楔内，但未必平移光滑或有法向余量。在各自楔内选一枚小平移的光滑非负概率平均，支在该楔中一枚固定紧集的 $h$ 倍，$h>0$。对 $C'_i,D'_i$ 分别作此平均为 $C'_{i,h},D'_{i,h}$。它们满足 (4)，平移导数界可依赖 $h$。由谱锥
$$
   \|(U(p)-1)\xi\|_{\mathcal G_s}
              \le C |p|^{1/2-s}\|\xi\|_{\mathcal G_{1/2}}.
$$
对上述两算子的平移共轭依次使用，并按插值在 $\mathcal G_s$ 上使用其共同上盖，得到
$$
 \begin{aligned}
 \|(C'_{i,h}D'_{i,h}-C'_iD'_i)\Omega\|_{\mathcal G_s}
           +\|((C'_{i,h}D'_{i,h})^*-(C'_i D'_i)^*)\Omega\|_{\mathcal G_s}
            \le C h^{1/2-s}.
 \end{aligned}
$$

先固定 $h$ 用 (4)，再送 $h\downarrow0$，由 (3) 得 (7) 趋零。再对 $f$ 取横向近似单位便得到点源结论。两次取极限都只用负图与图差，不需共轭后有更高法向正则性。

## 磁词

把跨符号严格类空的磁窗分别移到两侧，保留每侧的词序。它们的乘积及伴随在真空上，可按 (3) 的对偶图由上节的有界光滑测试一致逼近。这里说明极限次序。对实磁窗先用其自伴场 $X$，以 $X\mathbf1_{|X|\le B}$ 截断，然后在原支撑容许的固定小半径 $h$ 内作实平移光滑卷积。每枚截过的场都是相应代数的有界元，平移导数上盖为 $C_{j,h}B$。对未截场及其磁词，相同卷积随 $h\to0$ 在需要的正图上恢复原式，由 t16x [实时间能量界][energy]及磁测试连续性即可。

固定 $h$ 后，按 08 [磁词逼近 (2)][half]的谱尾步骤，在普通范数由高图输入有
$$
 \|(X-X\mathbf1_{|X|\le B})E^{-2(k+1)}\|
                     \le B^{-k}\|X^{k+1}E^{-2(k+1)}\|\le C_k B^{-k}.
$$
卷积后正整数能量图上同样成立，只需将导数移至卷积核与输入。逐因子替换，左边每枚已截场至多付 $C_h B$，右边未截场按固定更高图估计。先取 $k$ 大于词长，再送 $B\to\infty$，伴随倒序同证。因而 (7) 的结论先在这些固定截断和卷积上取 $i\to\infty$，再撤两者，证明 (2)。复窗按线性分解。

**使用范围。** (2) 没有直接越过 $u_j=0$，也不要求一般类时的跨侧磁词满足 (6)。11 [接触稿 (1)–(4)][contact]在两两严格类空的乘积上去掉零面，t16x [同伦 (1)–(4)][homotopy]分别移动各菱形内的点，再用共同时间的非零总能，给涂抹后真实局部的结论。这里的几何与 06 [两截锥 (3)][disk]有关，但若两个截锥都选同一 $u$ 轴，外区分居两侧，末条曲线仍须经过空档。不能直接援用两截锥原结论。上述各步为条件候选。

[below]: ../../20261211-ising-c4-08-even-spectrum/screen/below.md
[cross]: ../../20261211-ising-c4-08-even-spectrum/screen/cross.md
[half]: ../../20261211-ising-c4-08-even-spectrum/screen/half.md
[orbit]: ../../20261211-ising-c4-02-entropy/review/orbit.md
[local]: ../../20261211-ising-c4-02-entropy/review/local.md
[shape]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
[scan]: ../../20261211-c4-06-exterior-response/jet/scan.md
[scalar]: ../../20261211-conformal-locality/light/scalar.md
[energy]: ../../20261211-ising-kac-fold/modular/energy.md
[contact]: ../../20261212-ising-11-scale-rigidity/contact.md
[homotopy]: ../../20261211-ising-kac-fold/mirror/homotopy.md
[disk]: ../../20261211-c4-06-exterior-response/disk/intersection.md
