# 远楔的任意降频探测器消去单磁记录

沿用[两侧差 (1)](gap.md)、[楔的半圈 (1)–(3)](../modular/wedge.md)、t16w [相反调制 (1)–(5)][beat]、[倾楔 (1)–(2)][tilted]的候选前提。受 07 端提出的远环应力半圈检验启发。固定一枚实际切线或上游估计一致的实际切线列。此处允许外测试为整个远楔的单位球，随尺度任意变化。只取 $K=cR$，$c>0$ 固定，$\chi$ 实光滑紧支于 $(c^2,\infty)$。若轮换密度，末节另列所需输入。

## 结论

相位 $a u+b v-k y$，能量 $D=(a+b)/\sqrt2$，$E=1+D$。用[相反调制 (2)][beat]的内部向量 $C_{R,cR}$。取实数 $d_R\ge1$，假设对某个固定 $m$
$$
                   \|(1+M)^{-m}C_{R,cR}\|\le C d_R .                \tag{1}
$$
点上的记录和任意时空光滑窗记录分别为
$$
   w_R(f)= i b\,\widehat f(k) C_{R,cR}/d_R,\qquad
   z_R(h)= i b\,\widehat h(a,b,k) C_{R,cR}/d_R,
$$
其中 $f$ 先取实光滑紧支的横窗，$h$ 可取任意 Schwartz 窗。真空波按 $db\,dk/b$ 读取。写 $\tau_p$ 为时空平移自同构。$\mathcal B_R$ 取局域在
$$
             -u>\ell_R,\ v>\ell_R,\qquad \ell_R\longrightarrow\infty
$$
的任意有界算子，$\|\mathcal B_R\|\le1$。可以用整个开楔内紧局域代数并的弱闭包。取 $\kappa$ 为 Schwartz 窗，$\widehat\kappa$ 紧支且在 $\Delta a<0$ 或在 $\Delta b<0$。则
$$
  \boxed{\quad
     C_R=\int\kappa(p)\tau_p(\mathcal B_R)\,dp
       \quad\Longrightarrow\quad \|C_R z_R(h)\|\longrightarrow0 .
  \quad}                                                           \tag{2}
$$
另一侧 $u>\ell_R,-v>\ell_R$ 亦同。$\ell_R$ 不须与 $R$ 的任何函数比较。结论还允许固定有限个上述转移切片之和。此处 $C_R$ 是降频算子，与 $C_{R,cR}$ 不同。

## 点记录和推进

记归一 Hermitian 型 $P_R^\pm=A_R^\pm(f)/d_R$ 为[两侧差](gap.md)中未作 $u,v$ 涂抹的点型。记 $\mathsf B_s$ 为保持横坐标的纵向推进，参数取使右楔半圈向上，即在该楔上 $\mathsf B_{i\pi} B\Omega=J B^*\Omega$。用到
$$
 \begin{aligned}
   &\|E^{-q}(P_R^+-P_R^-)E^{-q}\|=o(1),\qquad
       \|E^{-q}(P_R^\pm\Omega-w_R(f))\|=o(1),\\
   &\|E^{-q}w_R(f)\|\le C_f,\qquad
      \mathsf B_s w_R(f)=e^{\pm s}w_R(f).                            \tag{3}
 \end{aligned}
$$
最后一式正负取决于推进参数方向，固定后不变。首行分别用[两侧差 (1)](gap.md)和[类空稿 (4) 的真空计算][space]在作时空卷积前的逐 $b$ 版本。具体地，固定 $b$ 后主项外有内部和横动量二次范数 $O_f(b R^{\beta-3/2}/d_R)$，以 $E^{-q}$ 消去 $b$ 大端，小端用 $b\,db$。第二行由 (1) 与 $D\ge M$ 给出。推进在光前标架只平移 $\log b$，不动 $k,M$ 和重数。取 $q$ 充分大。特别对任意固定 $L$，$\mathbf1_{D\le L}w_R(f)$ 一致有界，光滑紧频截断后的向量对推进有一致连续模。

## 半圈的上下两边

令 $\xi_R$ 为任意共同能量带 $D\le L$ 内范数有界的向量列，另要求
$$
                 \sup_R\|(\mathsf B_t-1)\xi_R\|
                                      \longrightarrow0\quad(t\to0).
                                                                    \tag{4}
$$
下一段只用其有界能带。先将 $\kappa$ 在时空原点半径 $\ell_R/4$ 内作光滑截断，记降频算子为 $\widetilde C_R$，令 $B_R=\widetilde C_R^*\widetilde C_R$。$B_R$ 在右楔有严格余量。它及一切固定阶平移导数范数一致有界，换成 $C_R^* C_R$ 的这些误差全为 $o(1)$。后一替换只在已经用 (3) 消去 $P_R^\pm$ 后才作。

考察条带标量函数
$$
               F_R(s)=\langle\xi_R,P_R^+\mathsf B_s B_R\Omega\rangle,
                                \qquad 0\le\Im s\le\pi .             \tag{5}
$$
内积第二槽线性。对每个固定 $R$，它在开带全纯，连续至边界，增长至多 $C_R' e^{q'|\Re s|}$。确实 $B_R\Omega$ 的所有平移导数都是楔内平滑元的真空向量，故亦可用半圈公式。将能量因子越过 $\mathsf B_s$ 后只出现 $\cosh s,\sinh s$ 的固定阶多项式。可先在解析向量的标量配对中从实边延拓这些等式，再用能量闭性。$P_R^+$ 在某个固定阶图上有界，常数此处可依赖 $R$。

实轴上以 $B_{R,s}=\mathsf B_s B_R\mathsf B_s^*$ 表示推进后的算子。按[倾楔 (2)][tilted]，此算子和 $P_R^+$ 可交换，故
$$
 F_R(s)=\langle B_{R,s}^*\xi_R,w_R(f)\rangle+o(1)e^{q'|s|}.
                                                                    \tag{6}
$$
上边 $\mathsf B_{s+i\pi} B_R\Omega=\mathsf B_s J B_R^* J\Omega$。此时先用 (3) 换成 $P_R^-$，再与左楔算子交换，得到同式以 $J B_R^* J$ 取代 $B_R$。误差只付 $B_R$ 的固定阶平移导数和 $\xi_R$ 能带，因为 $\|E^q B_{R,s}^{\#}\xi_R\|\le C_L e^{q'|s|}$。支撑余量在每个实 $s$ 为正即可，交换处是精确等式。若 $B_R$ 用开楔弱闭包，先取单位球的紧局域强星逼近再作平移卷积，固定 $R$ 下在任意光滑槽按图收敛。

由此两边都满足 $|F_R(s)|\le C_L e^{q'|\Re s|}$，常数与 $R$ 无关。在 (5) 乘 $e^{-s^2}$，先用固定 $R$ 的粗界将两条竖边送走，再用最大值原理，得整个闭带的一致有界性。这一步不假设 $P_R^\pm$ 自身有一致图上盖。

## 用一边的开段消失

在 (6) 中以 $C_R^* C_R$ 代替 $B_R$，固定实紧段上的误差趋零。写 $C_{R,s}=\mathsf B_s C_R\mathsf B_s^*$。当转移严格降 $b$ 时，$C_{R,s}^*$ 严格升 $b$，下界为 $c_0 e^{\pm s}$。取充分靠相应一端的一枚固定实开段，使此下界超过 $\sqrt2 L$。于是
$$
               \mathbf1_{D\le L} C_{R,s}^*=0
$$
在整段成立。降 $a$ 时改用相反方向。故 (6) 的下边值在该开段一致趋零。由有界全纯函数的边界唯一性，$e^{-s^2}F_R(s)$ 在下边分布趋零。具体地映条带到圆盘，对任意子列的边值取弱星聚点。负 Fourier 系数仍为零，聚点是有界全纯函数的边值。其在一段弧上为零，由 Cauchy 积分在该弧内部作解析延拓即得整体为零。

还需要回到下边的 $s=0$。在实紧段，
$$
       \langle\xi_R,C_{R,s}^* C_{R,s}w_R(f)\rangle
         = e^{\mp s}\langle\mathsf B_{-s}\xi_R,C_R^* C_R w_R(f)\rangle .
$$
右边可给 $w_R(f)$ 插入一枚共同有限能带截断，因为转移紧，$\mathsf B_{-s}\xi_R$ 能带一致有界。故 (3)–(4) 给一致连续模。分布收敛和 (6) 合用即得
$$
                       \langle\xi_R,C_R^* C_R w_R(f)\rangle\to0.    \tag{7}
$$
这也说明不应对毫无推进连续性的低能测试直接断言点值收敛。

## 恢复时空窗

任意固定 $p$ 下，把 $\xi_R$ 换为 $U(-p)\xi_R$，$C_R$ 换为 $\tau_{-p}C_R$。仍满足 (4) 和远楔条件。故 (7) 容许把末槽换成 $U(p)w_R(f)$，前两项不动。该配对有不依赖于 $p$ 的上盖，由转移紧和末槽负图界即可。对 $p$ 作 Schwartz 积分，再用横窗逼近单位，可把末槽换成 $z_R(h)$。例如先取正横向近似单位，$\widehat f\to1$ 在紧频带一致，余部由 $h$ 的快降和 (1) 统一控制。

最后取 $\xi_R=\chi(D/L)z_R(h)$，$\chi$ 为实光滑紧支、在零附近为一，满足 (4)。由 (1) 和 $\widehat h$ 快降，$\xi_R$ 一致逼近 $z_R(h)$。送 $L\to\infty$ 即得 (2)。左楔版调换两侧的符号和推进参数。

## 使用边界

本证明只用 (3)、两侧精确楔交换和每个固定 $R$ 的有限图界。轮换 $\chi$ 时需在真空和两侧差各核对 (3)。若用 $b^j$ 的额外纵向导数，(3) 中的推进字符改为 $e^{\pm(j+1)s}$，其余不变。可将紧转移放宽到与两条非负半轴所张的闭象限不交的 Schwartz 转移，用一次范数逼近即可。没有从一楔的降频消失直接推出整张真面的能量紧性。远端可有许多任意低频份额，另有单一方向的角缝问题。

[beat]: ../../20261211-conformal-locality/light/beat.md
[tilted]: ../../20261211-conformal-locality/light/tilted.md
[space]: ../../20261211-conformal-locality/light/spacelike.md
