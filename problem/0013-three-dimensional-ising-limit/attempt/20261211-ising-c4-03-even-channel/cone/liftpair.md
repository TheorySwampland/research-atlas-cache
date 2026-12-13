# 在大切等距下提升任意窄份额副本

ising-max-03，Lacia。接[两中心实际位移 (1)–(4)](translatepair.md)、[直接收缩 (2)–(3)](parallel.md)（`e66fb34c`）和 02 [两个真空腿的低带 (4)][inner]、[固定强纤维的纵移尾 (1)][read]（`dd4accde`）的候选输入。这里先不涉及小环，沿用位移稿的翻号奇表，原单位为 $(u,v,y)$，大切单位 $(u,v/S^2,y/S)$。$R^{\lambda_-}\le S\le R^{\lambda_+}$，$0<\kappa_0<\kappa<\lambda_-<\lambda_+<1$，$W=R^\kappa$。

## 直接收缩对给定份额副本

令 $C_i$ 为同时分腿稿 (2) 对两个内盘精确交织的收缩。取非负光滑紧支概率核 $\rho$，令
$$
         B_i=\int \rho(t)e^{it S_i^2 b_{\Sigma,i}}
                                     C_i e^{-it S_i^2 b_i}\,dt .
$$
对原可分表，$[B_i x_i]=L_b x$ 由该稿 (3)。对任意给定位移稿的 $f_i,\theta,v$，即使它们**未在预定空环表内**，在三份输出有
$$
 \boxed{\qquad
    [B_i] I_f(\theta v_*)=
       [g_i(b_{1,i}^{\rm new},b_{2,i}^{\rm new})
             (A_{1,i}\Omega_i\otimes A_{2,i}\Omega_i)\otimes\Omega_i].
         \qquad}                                                     \tag{1}
$$
右侧两个新空间使用原物理坐标居中。$g_i(b_1,b_2)=\theta(b_1+b_2)f_i(b_2/(b_1+b_2))$。本页不声称所有只满足 $o(R_i^2)$ 导数界的乘子都满足 (1)，只用位移稿的小于一次幂窗口。

## 把误差放在输出的积真空

用位移稿 (1) 第二行的算子记为 $Z$，将两枚原 $A_j$ 的纵卷积另截到宽 $W$，误差为任意 $R$ 逆幂。$Z'$ 表对应的张量算子，旧份取恒等。$\|Z\|+\|Z'\|\le C W$。由于 $u$ 在固定有界段，$v$ 在 $O(W)$ 内，横窗固定，$B_i$ 的积分内每次逆平移后，所有支撑仍在直接收缩交织的两枚宏观内盘中（其半径趋于无穷）。因此
$$
        B_i Z= Z' B_i,\qquad
   \langle Z'\boldsymbol\Omega,B_i Z\Omega\rangle
                   =\langle Z'^* Z'\boldsymbol\Omega,B_i\Omega\rangle .
                                                                    \tag{2}
$$
$\boldsymbol\Omega$ 是三份积真空。$B_i\Omega$ 的真空重合趋一，可把原真空预先加入表，亦可直接用收缩构造。$B_i\Omega=\widehat\rho(S^2 b_\Sigma)C_i\Omega$，故对任一固定 $\epsilon>0$，$b_\Sigma>S^{-2+\epsilon}$ 处任意逆幂小。不能在 (2) 直接以 $\boldsymbol\Omega$ 替换 $B_i\Omega$ 后付 $W^2$。以下证明
$$
       \|\mathbf1_{b_\Sigma\le S^{-2+\epsilon}}
            (Z'^*Z'-\omega(Z'^*Z'))\boldsymbol\Omega\|=o(1)
                                                                    \tag{3}
$$
对充分小的 $\epsilon>0$ 成立。

## 低纵频的二次算子

固定一个中心，令 $E=L^2([-W,W],dt)$。写 $A(t)$ 为截过纵尾的元。映射 $D:E\to\mathcal H$，$q\mapsto\int q(t)A(t)\Omega\,dt$，范数一致有界，$a$ 的任意固定阶图也如此。事实上截断前用 $b$ 的正紧带与 $\log b$ 的一次导数图得到逐 $b$ 一致上盖，再用 Plancherel。原平移磨光后可取任意固定图，截断误差只多 $\sqrt{2W}$。考虑 Hilbert 张量积上的线性映射
$$
 T:\bar E\otimes E\to\mathcal H,\qquad
   h\mapsto\int h(t,t')\big(A(t)^*A(t')-
                        \omega(A(t)^*A(t'))\big)\Omega\,dt\,dt' .
$$
则 $\|(1+a)^j T\|\le C_j\sqrt W$，取算子形式伴随后换变量、共轭 $h$ 也一样。对每行 $t$，内积变量 $t'$ 用 $D$ 的估计，外行按 Cauchy 积分；$A(t)^*$ 的法向导数有共同上盖。这给出的是对全部二次可积核的界。

有某个 $\gamma>0$ 使
$$
        \|\mathbf1_{b\le S^{-2+\epsilon}} T\|\le C S^{-\gamma}.     \tag{4}
$$
先在 $a>S^\sigma$ 用高阶图。余带在 $(u,v/W,y/\sqrt W)$ 单位，用 02 收缩盘稿 (4)。积分算子翻号偶且已中心化，定位在固定菱形。因此对每个 $s<1$，其低频真空腿范数至多
$$
          C_s S^{m_s\sigma}
              (\sqrt W/S^{1-\epsilon})^s \sqrt W\,\|h\|_2 .
$$
这里全偶上盖只用两份真空腿，未用积分算子的粗范数。$W\le S^{\kappa/\lambda_-}$ 且 $\kappa/\lambda_-<1$，先令 $s$ 充分近一，再取 $\sigma,\epsilon$ 小即得 (4)。

令 $q=\check g_i\mathbf1_{[-W,W]^2}\in E\otimes E$，$\|q\|_2\le C$。$Z'^* Z'\boldsymbol\Omega$ 两份均非真空的部分正是把 $\bar q\otimes q$ 换序后作用 $T_1\otimes T_2$。在总低带内可分别限两份低带，故其范数至多 $C S^{-2\gamma}$。若只有一份非真空，另一份真空配对对应先将 $q$ 在该变量作用 $D$，再取这变量的偏迹。所得积分核的 Hilbert–Schmidt 范数至多迹范数，后者至多 $C\|q\|_2^2$。故由 (4) 另付 $C S^{-\gamma}$。这证明 (3)，没有按 Schmidt 秩求和。

回到 (2)，右侧为 $\|Z'\boldsymbol\Omega\|^2+o(1)$。两份的 Fourier 展开直接给 $Z'\boldsymbol\Omega$ 与 (1) 右侧逐项普通误差趋零，范数极限由连续纤维给出。左输入的范数极限与之相同，见位移稿 (1)。$B_i$ 为收缩，比较平方距离得 (1)。因此对任一在右侧按此法得到的 $Y'$ 和原空环表中的 $w$，
$$
                  \langle Y',L_b w\rangle
                          =\langle I_f(\theta v_*),w\rangle .        \tag{5}
$$
毕竟同一收缩在 (1) 的输入上保范。按各自正紧带的一致强纤维逼近，(5) 也适用于两枚任意固定奇强纤维与这份标量系数之积。误差只乘 $f_i$ 的二次范数。

[inner]: ../../20261211-ising-c4-02-entropy/beam/inner.md
[read]: ../../20261211-ising-c4-02-entropy/beam/read.md
