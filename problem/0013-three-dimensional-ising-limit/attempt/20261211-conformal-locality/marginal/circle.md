# 单边 Fourier 检验足以恢复有标签总变差

Lacia。此页是测度引理，供[远楔相位 (4)](packet.md)使用。关键是只用一致有界的解析测试，避免对一般有界测试直接作单边频率投影。

在圆周上取可数列有限正测度 $\nu_{i,l}$，$\sum_l\nu_{i,l}(\mathbb T)\le C$。圆周用归一 Lebesgue 测度。所有极限沿同一超滤。假设对任意序列的解析三角多项式 $p_{i,l}$，若
$$
        \sup_{i,l}\|p_{i,l}\|_\infty\le1,\qquad
        \lim_\omega\sup_l|\widehat p_{i,l}(n)|=0
                           \quad (n\ge0\text{ 固定}),
$$
则
$$
                \lim_\omega\sum_l\int p_{i,l}\,d\nu_{i,l}=0 .         \tag{1}
$$
每个 $i$ 限有限多个非零标号即可，余项对单份 $i$ 按总质量可略。结论为
$$
 \boxed{\begin{aligned}
   &\sup_l |E_{i,l}|\to_\omega0
         &&\Longrightarrow\quad
                   \sum_l\nu_{i,l}(E_{i,l})\to_\omega0,\\
   &\sup_l|\tau_{i,l}|\to_\omega0
         &&\Longrightarrow\quad
          \sum_l\|\nu_{i,l}(\cdot+\tau_{i,l})-\nu_{i,l}\|_{\rm TV}
                                                \to_\omega0 .
 \end{aligned}}                                                     \tag{2}
$$
第一项对任意 Borel 集。第二项允许各标号用不同的平移。

## 小集

(1) 可用于一致有界的闭圆盘代数元，逐标号用解析 Fejér 多项式一致逼近，误差取 $1/i$ 即可。每个测试的低阶系数可在任一固定内圆上用 Cauchy 控制。

先在每个 $E_{i,l}$ 中取紧集，略去的 $\nu_{i,l}$ 质量总和不超过 $1/i$。取光滑 $0\le f_{i,l}\le1$，在这份紧集上恒一，一次范数一致趋零。取
$$
            H_f(z)=\widehat f(0)+2\sum_{n\ge1}\widehat f(n)z^n .
$$
$H_f$ 有非负实部，边界实部为 $f$。取 $p=H_f/(1+H_f)$，上确界不超过一，实部非负且在所需紧集上至少为 $1/2$。每个严格内圆上 $H_f$ 一致趋零。代入 (1) 得首式。

## 竖条截断

更一般地，若光滑实测试 $|f_{i,l}|\le1$ 的每个固定 Fourier 系数对 $l$ 一致趋零，则
$$
                 \lim_\omega\sum_l\int f_{i,l}\,d\nu_{i,l}=0 .       \tag{3}
$$
令 $T\ge4$ 固定，取闭圆盘代数元
$$
                 p=T\tan(H_f/T).
$$
由于 $|\Re H_f|\le1$，有 $|p|\le 2T$ 且 $|\Re p|\le2$。第二个界从
$\Re\tan(x+iy)=\sin(2x)/(\cos(2x)+\cosh(2y))$ 直接得出。严格内圆上 $H_f$ 一致趋零，故固定 $T$ 由 (1) 得结论对 $\Re p$ 成立。在 $|H_f|\le L$ 上，$\Re p$ 随 $T\to\infty$ 一致逼近 $f$。由 Parseval，$\int |H_f|^2\le 2$，其余集的长度至多 $2/L^2$。先用 (2) 首行使这部分的谱质量总和任意小，再增大 $T$。严格地，首行蕴含
$\lim_{\epsilon\downarrow0}\lim_\omega\sup_{\sup_l |E_l|\le\epsilon}\sum_l\nu_{i,l}(E_l)=0$，否则取缓慢递减的对角列。这里必须有实部与 $T$ 无关的界。

在每个标号取实光滑单位球的平移差，除二后是 (3) 的许可测试。用正负号逐项取得同号且逼近总变差，圆周上正则性允许如此做，误差按标号可和。由此得 (2) 次行。反过来，总变差一致连续模也给出 (3)，固定小宽度卷积即得。
