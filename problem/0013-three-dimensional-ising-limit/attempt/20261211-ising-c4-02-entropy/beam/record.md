# 每个固定短尺度的逐中心双磁公式

Lacia，ising-max-02。续[平台 (1)–(5)](plateau.md)，用 03 [全尺度 (1)–(5)][ave]（8396137a）、[整波 (1)–(2)][all]（32c367db）、[质心规范 (1)–(3)][read]（fbc2e135）、[双团 (5)][double]（7505843c）、[双副本 (1)][copy]和[全奇短带 (1)](../glancing/uniform.md)（2442d899）。所引上游按候选使用。固定 $X$，$h$ 在该切线内趋零。取固定的 $\mathcal C,F,\psi,f,e$ 和 03 的 $db/(4\pi b),dY$ 规范，$F,\psi$ 可取实，复数用线性组合。

## 结论

先取平台几何。记 $K=K_X(h)$，$X_h=\sigma_{\log h}X$，$D_w=w(1-w)$，$d(c_1,c_2,w)=f(c_1+w(c_2-c_1))\psi(w)D_X(c_2-c_1,w)$。$D_X$ 是原切线的开线段密度。对任意再缩极限 $U$ 写
$$
   {\cal A}_U(c)=-4\pi F(b) D_w^{3/4} d(c_1,c_2,w)
                                   Z^\circ_U\otimes Z^\circ_U,
   \quad V^\otimes=Q_1+Q_2,\quad Q_j=b_j(Y_j^2+\Lambda_j^2).
$$
这里 $b=b_1+b_2,\ w=b_2/b$，$\mathcal A$ 在 $X_j=\sqrt{b_j/b}\,Y_j$ 坐标上取常数，按有界 $V^\otimes$ 窗读。写 $q_{h,c}=V_c/h^2$。对任意 $h_i\downarrow0,\ c_i\to_\omega c_*,\ X_{h_i}\to_\omega U$，任意 $G\in C^\infty_c([0,\infty))$ 或 $G(t)=e^{-t/2}$，有短单位强双副本公式
$$
 \boxed{\qquad
 [K_X(h_i)G(q_{h_i,c_i})x]=
                     I\big(G(V^\otimes){\cal A}_U(c_*)\big).
 \qquad}                                                          \tag{1}
$$
$I$ 采用该列移动中心。另有一致的普通范数与法向一次能量公式，$a[\xi]=\|\sqrt a\,\xi\|^2$，
$$
 \boxed{\begin{aligned}
  K^2\|G(q_{h,c})x\|^2
    &=\|G(V^\otimes){\cal A}_{X_h}(c)\|^2+o(1),\\
  K^2 h^2 a[G(q_{h,c})x]
    &=\|\sqrt{2V^\otimes}G'(V^\otimes){\cal A}_{X_h}(c)\|^2+o(1).
 \end{aligned}}                                                    \tag{2}
$$
$h\downarrow0$ 的误差在 $c\in\mathcal C$ 上一致。短单位 $a$ 谱的一次矩也紧。未假设 $d$ 离零，未取轨道平均。这里的 $h$ 和原格距是两种不同的量。

## 纪录在同一中心上取

令 $w_{h,c}=e^{-q_{h,c}/2}x$。沿用全尺度稿 (3) 中的 $\epsilon$，使 $2\beta+2\epsilon<p_0<3/2$。该稿 (4) 可在下述条件下直接用
$$
 \lambda_i=1/(K_X(h_i)s_i)\le C,\qquad
 \|\mathbf1_{V_{c_i}\le t^2 h_i^2}x\|
       \le C s_i\,t^{2\epsilon} K_X(h_i)/K_X(th_i),
          \quad t=2^l,\quad l\ge0,\quad th_i\le1.                  \tag{3}
$$
确实 $B_X(r)=rK_X(r)$，右边正是该稿的真实增长。更大 $t$ 用 $\|x\|/s_i=O(h_i^{-2\beta})$。该稿的小质量假设只用来提供两楔制备，现由平台 (3) 直接提供。这不变动其零时面记录的原输入。为核对法向型，写 $\xi=F(b)f(Y)S_e$，将 $\psi(\tau)G(q)$ 当实乘子。由双团稿 (5) 前的型恒等式，$h^2a$ 直接打在 $\xi$ 的项除以 $s_i^2$ 后为 $O(h_i^2/s_i)$，因 $a\xi$ 范数固定，另一槽的范数由 (3) 为 $O(s_i)$。梯度打在 $\psi$ 的平方项为 $O(h_i^4/s_i^2)$，因为在正紧 $b$ 段 $\Gamma_a(\psi(\tau))\le C V_c$，见平台及 03 [内调和 (3)][twin]。而 $\Gamma_a(V_c)=2V_c$，故主项为
$$
   s_i^{-2}\|\sqrt{2q_{h_i,c_i}}G'(q_{h_i,c_i})x\|^2 .             \tag{4}
$$
它由 (3) 有界，混合项趋零。先对实 $G$ 使用，复 $G$ 的型可在最后由下半连续性和实虚部分分别强收敛得到。其余局部余弦、纵推进和移动切口条件如全尺度稿。若范数极限零，仍按该稿 (4) 后用有限窗内测试。于是
$$
             [w_{h_i,c_i}/s_i]
               =I\big((\lim_\omega\lambda_i)
                            e^{-V^\otimes/2}{\cal A}_U(c_*)\big).
                                                                    \tag{5}
$$

若 $K_X(h)\|w_{h,c}\|$ 在中心盒上无共同上盖，选使它发散的 $(h'_i,c_i)$。各自在 $[h'_i,1]$ **保持 $c_i$ 不变**取最大点 $h_i$，必趋零。设 $s_i=\|w_{h_i,c_i}\|$。以 $e^{1/2}\|w_{th_i,c_i}\|$ 估计 (3) 左侧，得 (3)，且 $\lambda_i\to0$。这与 (5) 左侧每次都是单位波矛盾。已有共同上盖，任意列可直接用 $s_i=1/K_X(h_i)$ 得到 (3)，再取 (5)。紧窗由指数乘有界函数得到，$I$ 交织真实 $V$。这证 (1)。短带代表强连续及真实增长给 (2) 首行，连同 (4) 给实窗第二行。此处亦可取任意固定快降光滑窗，用 (3) 和多项式增长去尾。

## 一次能量没有余项

对实紧窗 $G$，在乘积内
$$
  (a_1+a_2)[G(V^\otimes)\mathcal A_U]
       =\|\sqrt{2V^\otimes}G'(V^\otimes)\mathcal A_U\|^2 .          \tag{6}
$$
给出图域解释。用全奇短带稿 (1) 的低质量代表 $u_\epsilon$ 逼 $Z^\circ$，即取 $M\le\epsilon$ 的磁点除以该截断的范数平方，按此处的磁点规范。其范数 $O(\epsilon^{-\delta_+})$，在每个有限长度窗内强收敛。质心上先乘一个光滑紧窗，在所需的质心盒及稍大邻域恒一。式 (6) 的左边对这样的双低频波使用型恒等式，打到质心的二阶导数在该盒内为零，内部二阶项在局部配对中为 $O(\epsilon^{2-2\delta_+})$。同样估计两枚近似的差，梯度主项的差由有限长度强收敛趋零，故是型图 Cauchy 列。闭性给 (6)。撤紧窗到指数用多项式增长及 (6) 作用于截断差即可。

由强双副本交织总平移，短单位 $a$ 连续紧谱函数的二次积分收敛到 (6) 所对应的谱积分。真实总一次矩按 (4) 收敛到 (6)，故高频一次矩一致可撤。由截谱得到平方根图的强双副本公式，亦对固定有限复线性组合成立。这说明 (2) 的第二式确实在同一副本内取等。

## 撤质心平台

任意固定间隙内 $f$ 和内紧 $\psi$，可把中心盒有限细分，取新平台 $f_{\rm pl}$ 在每个小盒的可能质心邻域恒一，必要时也缩端窗。对其母波已证 (1)–(2)。以光滑乘子 $f(\bar Y_c)$ 代替 $f(Y)$。在小 $U_c$ 上由平台 (2) 差至多 $C\sqrt{V_c}$，其余由紧窗或指数忽略。用平台母波的 (3) 得归一差 $O(h)$。在半图上，差乘子的梯度一致有界，打在其上的平方项再付 $h^2$。具体把 $\psi(\tau)$ 留在该项的输入上，以稍宽平台母波及 (3) 控制；打在 $\psi$、$G$ 及原 $\xi$ 上的项分别如 (4) 前估计，打在 $G$ 上的项再乘差的平方。故图差亦趋零。对移动中心的 $f(\bar Y_c)$ 沿列可直接换成 $f(\bar Y_{c_*})$，用共同上盖及同一型估计。后者并入份额窗即可。故本页 (1)–(2) 对 03 全尺度稿的原测试仍然成立。

[ave]: ../../20261211-ising-c4-03-even-channel/cone/average.md
[all]: ../../20261211-ising-c4-03-even-channel/cone/assemble.md
[read]: ../../20261211-ising-c4-03-even-channel/cone/read.md
[double]: ../../20261211-ising-c4-03-even-channel/cone/double.md
[copy]: ../../20261211-ising-c4-03-even-channel/cone/copy.md
[twin]: ../../20261211-ising-c4-03-even-channel/cone/twin.md
