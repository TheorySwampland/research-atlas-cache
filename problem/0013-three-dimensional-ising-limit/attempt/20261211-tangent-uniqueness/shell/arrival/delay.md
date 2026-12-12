# 低频延迟的两份正平方和

Lacia，t16v。用[反向支撑 (1)–(4)](return.md)、[上半面 (1)–(6)](inner.md)、t16y [质量矩的原波 (2)](../../../20261211-scale-rigidity/traceprobe/width.md)及其上游候选输入。此处全在实际切线的移动带上。只使用实轴的物理质量测度，不假设其有密度。标量磁角行 $m=j=0$ 上吸收角测度常数，将质量空间记作 $L^2(d\nu)$，$d\nu=2\pi d\rho_X$，热磁点的振幅为 $e^{-sE}$。

## 一份可计算的上盖

取 $b>0$，$v$ 是单磁角零向量，振幅为
$$
            v(M,E)=\sum_{k=1}^N M^{2k}h_k(E)
$$
其中 $h_k(|x|^2)$ 是辅助平面上的径向 Schwartz 函数，Fourier 支在 $|p|< b$。不取零次项。于是 $v$ 的 $A=2\sqrt P$ 谱至多为 $b$，由 t16y (2) 对 $P_{b^2/4}$ 的版本，或用该稿的缩盘投影及[共同谱带 (3)](../../../20261211-scale-rigidity/traceprobe/band.md)。定义
$$
     f(M)=v(M,M),\quad F_r(M)=v(M,M+r^2),\quad
     G_r(M)=\mathbf1_{2M<r^2} v(M,r^2-M),
          \qquad r\in\mathbb R .
$$
按单磁角零行把 $f,F_r$ 嵌入 $\mathcal I$。用[反向稿](return.md)的 $k_v$，令
$$
           w(r)=e^{-ibr}\frac{k_v(r)}{\sqrt{2r}}
$$
取下半面开方的边值。则有同一份 $\omega_f\in\mathcal O$ 使
$$
 \boxed{\begin{aligned}
    &\int_{\mathbb R}\!\frac{\|(U(r)f-\omega_f)\|^2}{r^2}\,dr+
      \int_{\mathbb R}\!\frac{\|w(r)-\omega_f\|^2}{r^2}\,dr\\
    &\quad =
      \int_{\mathbb R}\!
       \frac{\|e^{-ibr}F_r-f\|^2+\|w(r)-e^{-ibr}U(r)F_r\|^2}
                  {r^2}\,dr\\
    &\quad \le
      \int_{\mathbb R}\!
         \frac{\|e^{-ibr}F_r-f\|^2+\|G_r\|^2}{r^2}\,dr <\infty .
 \end{aligned}}                                                    \tag{1}
$$
$U(r)$ 是上半面内函数的边值。首个积分只依赖 $f$，所以可以对所有给出相同 $f$ 的 $v$ 与上端 $b$ 取下确界。特别可以加入任意有限个在 $E=M$ 取零的质量多项式测试。这个上盖不保留未知的 $G$ 支投影。

## 两侧商的证明

由反向稿的交织，第二组输入对 $S$ 分解后逐纤维是收缩。将 $dr$ 规范下的振幅除以 $\sqrt{2r}$ 后，$G$ 组的输入恰有模 $\|G_r\|$，因为 $|dE/dr|=2|r|$。与 $U(r)$ 的像正交。故
$$
          U(r)^*w(r)=e^{-ibr}F_r,\qquad
               \|w(r)-e^{-ibr}U(r)F_r\|\le\|G_r\| .               \tag{2}
$$
近零 $F_r-f=O(r^2)$ 依质量积分和 Schwartz 上盖，$\|G_r\|\le C |r|^4\nu([0,r^2/2])^{1/2}$。远端两项快速趋零。特别 $w\in L^2$，且 $\Delta(r)=(U(r)f-w(r))/r$ 在 $L^2$，由 (2) 已得 (1) 右侧上盖。

$w$ 的 Fourier 支在非正半轴。事实上按反向支撑，$e^{-ibr}k_v$ 已有这个支撑。乘 $(2r-2i\epsilon)^{-1/2}$ 是下半面的有界全纯乘子，实轴上按 $|2r|^{-1/2}$ 支配即可取二次极限。$U(r)f$ 则有非负 Fourier 支。把 $\Delta$ 分成非负与非正半轴的正交投影 $\Delta_+,\Delta_-$。于是
$$
         U(r)f-r\Delta_+(r)=w(r)+r\Delta_-(r) .
$$
左右频率支集交只在零，公共值是多项式。除以 $1+|r|$ 后可积平方，故只能是常数 $\omega_f$。由 $\Delta_\pm$ 正交及 (2) 得 (1)。第一项有限也直接给常数唯一。以趋零区间取平均看出 $\|\omega_f\|=\|f\|$，或由下段取极限。

## 对应上半面的损失

用上半面的 Poisson 核 $P_y(r)=y/(\pi(r^2+y^2))$，则
$$
 \boxed{\qquad
       \lim_{y\downarrow0}
         \frac{\|f\|^2-\|U(iy)f\|^2}{y}
          =\frac1\pi\int_{\mathbb R}
                           \frac{\|U(r)f-\omega_f\|^2}{r^2}\,dr .
       \qquad}                                                      \tag{3}
$$
确实 Poisson 平均左侧的分子等于边值相对于 $\omega_f$ 的均方差减去 $\|U(iy)f-\omega_f\|^2$，因边值等距。末项为 $o(y)$，由 $\Delta_+$ 的二次可积性，在 $|r|\le\eta$ 用 Schwarz 及 $\sup_r P_y(r)r^2\le y/\pi$，在 $|r|>\eta$ 用 $\|rP_y\|_{L^2(|r|>\eta)}=O_\eta(y)$，先送 $y$ 再送 $\eta$。得 (3)。同样 $\omega_f$ 也是 $w$ 在负虚轴的极限。

(3) 正是 02 [角损失 (1)–(2)](../../../20261211-ising-c4-02-entropy/border/angle.md)的中心行在零点的归一损失。此式和 (1) 的第二个平方须一起考虑。即使 $|D|=1$，中心行本身仍可能有严格正的延迟。尚未从这个上盖反推出原磁质量的齐次性。
