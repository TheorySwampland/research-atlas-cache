# 主项存在性恰好要求四分之三阶角域

本页沿用[高质量带 (1)–(3)](band.md)的候选前提，不额外假设质量二阶差。给出一个纯闭型的判据。$A$ 包含对数坐标的 $1/4$，$d=-u_\ell(1)/2$，$c=\sqrt{\pi/2}\,d$，$T=iC$，$\mathscr G=\operatorname{Dom}\mathsf M$，$\|\psi\|_{\mathscr G}=\|(1+\mathsf M^2)^{1/2}\psi\|$。以 $\mathcal N_t$ 表 $L_A=(1+A)^{1/2}$ 的 Hilbert 标度，范数 $\|L_A^t u\|_{\mathcal N}$。特别 $\mathcal N_1=\mathcal V_A$。

## 结论

令 $\mathscr D$ 为有紧中心支撑的 $\phi\in\operatorname{Dom}\mathsf M^2$，要求 $\phi,\mathsf M^2\phi$ 均支在某个 $0\le\lambda\le L$。它在 $\mathscr G$ 中稠密，见[高质量带 (4)](band.md#质量窗给任意阶长度尾)。记
$$
         \langle\phi,E_*\rangle
                  =\tfrac12\langle\mathsf M^2\phi,\lambda c\rangle
                             \qquad(\phi\in\mathscr D).
$$
则
$$
 \boxed{\quad
        E_*\in\mathscr G^*
        \quad\Longleftrightarrow\quad
        T d\in\mathcal N_{-1/2}
        \quad\Longleftrightarrow\quad
        d\in\operatorname{Dom}A^{3/4}.
       \quad}                                                       \tag{1}
$$
在任一前提下，$E_*$ 在质量表示是同一份常向量 $e\in\mathcal W$。有绝对常数的双向比较
$$
   \boxed{\quad
       \|e\|^2-\|d\|^2
          \asymp \|(1+A)^{-1/4}(A-9/4)d\|^2 .
         \quad}                                                     \tag{2}
$$
因此 [高质量带](band.md) 的每个 $L_{a,b}$ 满足
$$
        L_{a,b}\ge \|d\|^2+
              c_*\int_{[0,\infty)}
                \frac{(t-9/4)^2}{\sqrt{1+t}}\,d\|\mathbf1_{\{A\le t\}}d\|^2
                                                                    \tag{3}
$$
其中 $c_*>0$ 为绝对常数。若该角积分发散，则任意固定相对宽度的高质量带都有超线性四阶加权质量。尚未由较低阶的质量矩证明角积分有限或为零。

## 一份径向平均

定义
$$
       \Gamma\psi=\int_0^\infty (1-e^{-\lambda})
                          \psi(\lambda)\,\frac{d\lambda}{\lambda}.
$$
底空间意义下可直接积分。零长度子空间不贡献。关键是
$$
       \Gamma:\mathscr G\longrightarrow\mathcal N_{1/2}
       \quad\text{有界且有有界线性右逆。}                            \tag{4}
$$
这不需要 $\mathscr G$ 控制单独的径向导数或角导数。

取正长度光滑二幂单位分解 $\chi_R$，$R=2^j$，支在 $[R/2,2R]$，对数导数一致有界。取稍大截断 $\eta_R$ 于其支撑恒一，支在 $I_R=[R/4,4R]$。记 $a_R=\Gamma(\chi_R\psi)$。由[联络型 (1)](../ward/connection.md)可得
$$
 \begin{aligned}
  \|a_R\|&\le C\min(1,R) R^{-1/2}\|\psi\|_{I_R},\\
  \|a_R\|_{\mathcal N_1}
       &\le C\min(1,R) R^{1/2}
           \big(\|\mathsf M(\eta_R\psi)\|+R^{-1}\|\psi\|_{I_R}\big).
 \end{aligned}                                                       \tag{5}
$$
第一式为 Cauchy。对第二式，置 $x=\log\lambda$，$v(x)=\lambda^{-1/2}\eta_R\psi(\lambda)$。其 $L^2(dx)$ 范数至多 $C R^{-1}\|\psi\|_{I_R}$，对数闭型值为 $\|\mathsf M(\eta_R\psi)\|^2$。由 $\|\sqrt A u\|\le\sqrt{P(\xi)(u,u)}+|\xi|\|u\|$，$v$ 与一枚标量测试函数的积分在 $\mathcal N_1$ 中，其范数受测试函数 $H^1(dx)$ 范数乘底空间与闭型的联合图范数控制。所用测试为 $\lambda^{1/2}\chi_R(\lambda)(1-e^{-\lambda})$，$H^1$ 范数至多 $C R^{1/2}\min(1,R)$。这也允许将 $1-e^{-\lambda}$ 换成任意在该环上一阶对数导数及自身同受 $C\min(1,R)$ 控制的函数。

写 $b_R=\|\psi\|_{I_R}+\min(1,R)\|\mathsf M(\eta_R\psi)\|$，则
$$
                  \sum_R b_R^2\le C\|\psi\|_{\mathscr G}^2 .
$$
确实任取有限组 $f_R=\min(1,R)\eta_R$，再加 $f_0=(K-\sum f_R^2)^{1/2}$，$K$ 为充分大的固定常数。由环的有限重叠与 $|f_R'|\le C$，全部平方和为 $K$，普通导数平方和一致有界。按联络稿的长度双对易子，$\sum_i\|\mathsf M(f_i\psi)\|^2=K\|\mathsf M\psi\|^2+\int\sum_i|f_i'|^2\|\psi(\lambda)\|^2d\lambda$，这给所需的上盖。$f_0$ 可取常数加支在正长度紧集的光滑函数。

在 $R<1$，(5) 直接给 $\|a_R\|_{\mathcal N_1}\le C\sqrt R\,b_R$，可求和。在 $R\ge1$，对 $L_A$ 取二幂投影 $P_n=\mathbf1_{\{n\le L_A<2n\}}$，$n=1,2,4,\ldots$。由 (5)，
$$
        \|P_n a_R\|_{\mathcal N_{1/2}}
             \le C \min\!\big(\sqrt{n/R},\sqrt{R/n}\big)b_R .
$$
二幂指标上的卷积核绝对可和，故 $\sum_R a_R$ 在 $\mathcal N_{1/2}$ 收敛，且给 (4) 的有界性。

取非负非零 $\chi\in C_c^\infty(1,2)$。对 $u\in\mathcal N_{1/2}$ 置
$$
  (\mathcal J u)(\lambda)=\sum_n \alpha_n\chi(\lambda/n)P_n u,\qquad
   \alpha_n^{-1}=\int_1^2\chi(t)(1-e^{-nt})\frac{dt}t .
$$
$\alpha_n$ 单位量级，$\Gamma\mathcal J u=u$。各段支撑分离，质量型也无交叉。对单段取 $\mathcal T^{-1}$ 后用 $\sqrt{P(\xi)(v,v)}\le\|\sqrt A v\|+|\xi|\|v\|$，底空间及质量型的总和至多 $C(n+n^{-1})\|P_nu\|^2$。因此 $\|\mathcal J u\|_{\mathscr G}\le C\|u\|_{\mathcal N_{1/2}}$，先在有限带再用闭性。这证明 (4)。

## 端点和对偶

取 $v_c=\psi_c(\lambda)c$，$\psi_c=(1-(1+\lambda)e^{-\lambda})/\lambda$。对 $\phi\in\mathscr D$，有
$$
     \boxed{\quad
       \langle\phi,E_*\rangle-\langle\phi,(1+\mathsf M^2)v_c\rangle
                       =-2\langle\Gamma\phi,T c\rangle .
     \quad}                                                         \tag{6}
$$
第二项按质量型对偶。右侧对紧长度的 $\phi$ 可先按 $\mathcal N_1,\mathcal N_{-1}$ 解释，由 (5) 小端求和得 $\Gamma\phi\in\mathcal N_1$。不需要预设 (1) 的额外正则性。

具体令 $g(\lambda)=\lambda/2-\psi_c(\lambda)$。由[中心角方程 (3)](center.md)和紧支的联络型微分，
$$
   \mathsf M^2(gc)
        =(-g''+2g/\lambda^2)c
                   -2\lambda^{-2}(D+1)g\,T c
        =v_c-2\frac{1-e^{-\lambda}}{\lambda}T c
$$
在开半轴按型成立。先将 $g$ 在 $\phi,\mathsf M^2\phi$ 的长度支撑外截断。配对时不需考虑大端。再在 $[0,\epsilon]$ 内截零，$[2\epsilon,\infty)$ 取原值。因为 $g=O(\lambda^2)$，$g'=O(\lambda)$，$g''=O(1)$，产生的标量误差由支在 $[0,2\epsilon]$ 的有界系数控制。$T c$ 项的误差在 $d\log\lambda$ 下的系数及一次对数导数均为 $O(\lambda)$，故由 (5) 的小端估计，配对误差至多 $C\sqrt\epsilon\|\phi\|_{\mathscr G}\|T c\|_{\mathcal N_{-1}}$。左侧原来可直接用 $\mathsf M^2\phi$ 配对，去截断强收敛。得到 (6)，没有把 $e$ 的全部贡献预先规定为正长度上的函数。

若 $T c\in\mathcal N_{-1/2}$，(4)、(6) 给 $E_*\in\mathscr G^*$。反之若 $E_*$ 有界，可对 $u$ 支在有限 $L_A$ 谱带的 $\mathcal J u$ 使用 (6)。确实 $\mathcal J u$ 的长度支撑紧且远离零，可先乘有限中心截断，再用小时间余弦卷积在 $\mathscr G$ 中逼近，支撑保留在稍大的固定长度紧带上。此时 (5) 给 $\Gamma$ 到 $\mathcal N_1$ 的连续性，故可按图去逼近。得
$$
       |\langle u,T c\rangle|
           \le C\|u\|_{\mathcal N_{1/2}}\,
                      \|E_*-(1+\mathsf M^2)v_c\|_{\mathscr G^*}.
$$
有限带稠密，故 $T c\in\mathcal N_{-1/2}$。两方向共同给出
$$
    \|E_*-(1+\mathsf M^2)v_c\|_{\mathscr G^*}
                   \asymp\|T c\|_{\mathcal N_{-1/2}} .
$$
由 $(A-9/4)c=-3T c$ 得 (1)。

## 质量常向量

若 $E_*$ 有界，则 $V_p E_*=E_*$，其中 $V_p=\sqrt p\,U_{1/p}$。这可在 $\mathscr D$ 上用质量平方的二次齐次性和 $\lambda c$ 的长度幂直接核算，随后用图稠密性。因为 $V_p$ 在质量表示为 $f(s)\mapsto f(s/p)$，$E_*$ 属于权 $(1+s^2)^{-1}ds$ 的二次空间，所以是质量常向量 $e$。此时 (6) 的右侧在 $v_c$ 上为零，由 $T(c,c)=0$。与[质量差稿 (2)](phase.md#主项的严格代价)同样展开平方，得到
$$
    \|E_*-(1+\mathsf M^2)v_c\|_{\mathscr G^*}^2
                =\tfrac\pi2(\|e\|^2-\|d\|^2).
$$
这就证明 (2)。如果任意一个带下极限有限，[高质量带 (2)](band.md)已给出 $E_*$ 有界且 $R_0e=e$，故得 (3)。若每个带下极限无穷，(3) 按扩展实数解释。单由四分之三阶角域得到的质量常向量，本页不另断言其自旋奇偶性。
