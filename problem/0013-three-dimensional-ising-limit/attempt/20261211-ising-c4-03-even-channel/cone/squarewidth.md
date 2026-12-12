# 份额检验再缩到平方尺度

ising-max-03，Lacia。用[消去份额相位 (1)–(3)](erase.md)（`fbc2e135`）、[双位置传播 (2)–(5)](twin.md)（`04d1194e`）、[取出一份](collar.md)中对谱紧空间的约化及其候选前件。$h_i=1/R_i$，用真实 $V_i$，$U_i=V_i/b$。下文 $\mathcal T_n$ 是能量、$V_i$、总纵推进谱紧的空间，不假设有界两楔制备。

## 结论

消去份额相位稿的结论全部可将 $h_i\|g_i'\|_\infty\to0$ 放宽为
$$
                  \boxed{\quad h_i^2\|g_i'\|_\infty\to_\omega0 .\quad} \tag{1}
$$
$g_i$ 仍一致有界。允许在固定两中心邻域各自恒为零和一的任意固定光滑分割 $d_2$ 上读取。对任意两个这样的分割，在相同 $g_i$ 下得到相同的 $\mathcal T_n$ 作用。

写 $z=[z_i]$ 为[固定质量截断稿](trace.md)的归一波，$v=I w\in\mathcal S$ 任取单位向量，$v_i$ 为单位代表。令 $\Pi$ 表在强双副本中按 $\tau$ 的谱投影。定义有限复测度
$$
       \nu_i(H)=\langle v_i,\mathbf1_H(\tau_i)z_i\rangle,\qquad
       \nu(H)=\langle w,\Pi(H) I^* z\rangle .
$$
对任意 $h_i^2\ll l_i\ll1$ 和任意固定紧支光滑概率密度 $\kappa$，$\kappa_l(t)=l^{-1}\kappa(t/l)$，
$$
       \boxed{\quad
               \|\nu_i*\kappa_{l_i}-\nu\|_{\rm TV}
                                             \to_\omega0 .
             \quad}                                                   \tag{2}
$$
这是与固定强双副本腿的交叉测度，没有对 $\|z_i\|^2$ 的全部份额分布作此断言。若 $Pz=0$，则 (2) 右侧的目标测度为零，仍给所有移动小格的总和约束。

## 有限长度内的守恒

限总 $b$ 正紧带。两个分割之差在两中心距离至少 $c/h_i$ 处才可能非零，故相应 $\tau_i$ 相差至多 $C h_i^2 U_i$。而乘子 $G_i=g_i(\tau_i)$ 满足
$$
            \Gamma_{2b a_i}(\Re G_i)+\Gamma_{2b a_i}(\Im G_i)
                     \le C h_i^4\|g_i'\|_\infty^2 U_i ,             \tag{3}
$$
同内调和稿 (3)。因此在每个固定 $\sqrt{U_i}\le L$ 窗上 $G_i$ 及伴随一致保一阶图，且与 $2ba_i$ 的交换子在两槽一阶图间趋零，由共轭型正性与极化。有限图且紧长度的列给稠密子空间，先在 $a_i$ 紧上端取测试，再加光滑长度窗，由普通范数和图上盖即可。故 $G=[G_i]$ 及伴随把 $\mathcal T_n$ 映入自身，因它们还与 $V_i,b_i,B_i$ 的群精确对易。不同分割的比较亦由 (1) 得出。

核对局部交换子足以交织演化。设 $D_i=\sqrt{2ba_i}$，$C_i(t)=\cos(tD_i)$，$S_i(t)=\sin(tD_i)/D_i$。$v_i$ 先取固定长度窗且 $\|v_i\|+\|D_i v_i\|$ 有界。则
$$
      \|(C_i(t)G_i-G_i C_i(t))v_i\|
                          \longrightarrow_\omega0\quad(t\text{ 固定}).
$$
与单位测试 $w_i$ 配对时它可先限于扩大 $|t|$ 的长度窗，由余弦传播。用波方程变分公式，
$$
   \langle w_i,(C_i(t)G_i-G_i C_i(t))v_i\rangle
        =-\int_0^t\langle S_i(t-s) w_i,
                        [D_i^2,G_i] C_i(s)v_i\rangle\,ds .
$$
此式按型，由对两个正弦余弦解作一次分部或谱截断再取图极限得到。原列每项的 $G_i$ 全局有有限一阶图代价，允许依赖指标。两测试均支在至多扩大 $2|t|$ 的长度窗，且图范数有共同上盖，故用 (3) 即得。于是 $G$ 交织 $\mathcal T_n$ 的余弦群族，因而与 $a$ 强对易。另在 $U_i$ 固定窗上，$g_i(\tau_i)\gamma(U_i)u_i$ 的一阶图界由 (3) 给出。这补齐消去份额相位稿证明中对 $g_i'$ 的全部使用。

## 转为总变差

$\nu$ 在份额上绝对连续，由强双副本 $db_1db_2/(b_1 b_2)$ 坐标。若 $f_i$ 为任意有界 Borel 单位窗，则 $g_i=f_i*\check\kappa_{l_i}$ 满足 (1)。其弱星极限按任意 $L^1$ 测试读取。用消去份额相位稿 (2) 得
$$
     \lim_\omega\int g_i\,d(\nu_i-\nu)=0 .
$$
对每个指标取近极大窗即可给平滑后的差的总变差趋零。最后 $\nu$ 本身平滑后按 $L^1$ 收敛，即得 (2)。
